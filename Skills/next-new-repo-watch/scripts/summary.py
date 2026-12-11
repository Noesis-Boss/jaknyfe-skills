#!/usr/bin/env python3
"""Regenerate RECOMMENDATIONS.md from per-video eval reports.

The reports accumulated several verdict formats over time.  This parser is
deliberately evidence-preserving: it records every explicit
INCLUDE/TRIAL/SKIP verdict it can tie to an owner/repo, deduplicates repeated
eval blocks to one report/repo/verdict entry, and flags repos that also
received a different verdict instead of silently picking a winner.

Per-video reports are the source of truth.  Digests summarize those reports
and are not re-parsed, which also keeps the watcher's own transcript
dependency out of the featured-repo index (see AGENTS.md, 2026-10-26).
Pending means an auto-extracted repo with no explicit verdict in its report.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
REPORTS = SKILL / "reports"
OUT = SKILL / "RECOMMENDATIONS.md"
STATE = SKILL / "state.json"

VERDICTS = ("INCLUDE", "TRIAL", "SKIP")
REPO = r"[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9_-])?/[A-Za-z0-9_.-]+"
# A transcript-error artifact / the watcher's dependency, never a featured
# repo merely because a digest or error body mentions it.
EXCLUDED = {"jdepoix/youtube-transcript-api", "owner/repo"}

LABEL = re.compile(
    r"\b(?:Recommendation|Verdict|Fit)(?:\s*\(episode\))?"
    r"(?:\*\*)?\s*:\s*(?:\*\*\s*)*(INCLUDE|TRIAL|SKIP)\b"
)
INLINE = re.compile(r"(?:—|–|->|→)\s*(?:\*\*)?\s*(INCLUDE|TRIAL|SKIP)\b")
TEMPLATE = "INCLUDE (install/adapt now) / TRIAL"


def _clean(repo):
    return repo.rstrip(".,):;*`").removesuffix(".git")


def _repo_in(text):
    match = re.search(r"github\.com/(" + REPO + r")", text)
    if match:
        return _clean(match.group(1))
    for pattern in (r"\*\*(" + REPO + r")\*\*", r"`(" + REPO + r")`",
                    r"\[(" + REPO + r")\]"):
        match = re.search(pattern, text)
        if match:
            return _clean(match.group(1))
    return None


def _candidate(line):
    """Repo named structurally by a heading or at the start of a bullet.

    URLs buried in Functionality prose are intentionally not candidates:
    they are often alternatives or forks, not the repo being evaluated.
    """
    line = line.strip()
    if re.match(r"^#{2,4}\s+", line):
        repo = _repo_in(line)
        if repo:
            return repo
        match = re.search(r"^#{2,4}\s+(?:\d+[.)]\s*)?(" + REPO + r")\b", line)
        return _clean(match.group(1)) if match else None
    match = re.match(
        r"^(?:(?:[-*]|\d+[.)])\s+)?(?:\*\*(" + REPO + r")\*\*|\[("
        + REPO + r")\]|`(" + REPO + r")`)", line)
    if match:
        return _clean(next(group for group in match.groups() if group))
    return None


def _auto_repos(lines):
    """Auto-extracted repos and their one-line descriptions, by lower name."""
    repos = {}
    in_block = False
    current = None
    for line in lines:
        if re.match(r"^## Auto-extracted repos\s*$", line):
            in_block, current = True, None
            continue
        if in_block and re.match(r"^## ", line):
            in_block, current = False, None
            continue
        if not in_block:
            continue
        if re.match(r"^- \*\*", line):
            repo = _candidate(line)
            current = repo.lower() if repo else None
            if repo and current not in EXCLUDED:
                repos.setdefault(current, {"name": repo, "desc": ""})
            else:
                current = None
        elif current and not repos[current]["desc"]:
            desc = line.strip().lstrip("-").strip()
            if desc and not desc.startswith("http"):
                repos[current]["desc"] = desc[:180]
    return repos


def parse_text(text, vid, title=""):
    lines = text.splitlines()
    if not title:
        match = re.search(r"(?m)^#\s*(.+)", text)
        title = re.sub(r"^New:\s*", "", match.group(1).strip()) if match else vid
    autos = _auto_repos(lines)
    found = {}  # (repo lower, verdict) -> entry; repeated blocks collapse

    def add(repo, verdict, line_no):
        if not repo or repo.lower() in EXCLUDED:
            return
        key = (repo.lower(), verdict)
        if key not in found:
            found[key] = {
                "name": autos.get(repo.lower(), {}).get("name", repo),
                "verdict": verdict,
                "url": f"https://github.com/{repo}",
                "desc": autos.get(repo.lower(), {}).get("desc", ""),
                "line": line_no,
            }

    i = 0
    while i < len(lines):
        line = lines[i]
        if TEMPLATE in line:
            i += 1
            continue
        grouped = re.match(r"^#{2,4}\s+(INCLUDE|TRIAL|SKIP)\s*$", line.strip())
        if grouped:
            j = i + 1
            while j < len(lines) and not re.match(r"^#{2,4}\s+", lines[j]):
                add(_candidate(lines[j]), grouped.group(1), j + 1)
                j += 1
            i = j
            continue

        label = LABEL.search(line)
        if label:
            verdict = label.group(1)
            repo = _candidate(line) or _repo_in(line.split(verdict, 1)[0])
            if not repo:
                # Verdict lines normally sit under their repo heading/bullet.
                # Sixty lines also covers single-repo reports whose eval
                # follows the auto-extracted block and template comment.
                for j in range(i - 1, max(-1, i - 60), -1):
                    repo = _candidate(lines[j])
                    if repo:
                        break
            add(repo, verdict, i + 1)
        elif re.match(r"^\s*(?:[-*]|\d+[.)]|#{2,4})\s+", line):
            inline = INLINE.search(line)
            if inline:
                # Inline verdicts must name their own repo.  Otherwise a
                # no-repo product bullet ending "-> SKIP" would inherit
                # whichever repo happened to precede it.
                add(_candidate(line), inline.group(1), i + 1)
        i += 1

    evaluated = {repo for repo, _ in found}
    pending = [autos[key] for key in sorted(autos) if key not in evaluated]
    return {"vid": vid, "title": title, "repos": list(found.values()),
            "pending_repos": pending}


def parse_report(path, title=""):
    return parse_text(path.read_text(errors="replace"), path.stem, title)


def main():
    state = {}
    if STATE.exists():
        try:
            state = json.loads(STATE.read_text()).get("processed", {})
        except (ValueError, OSError):
            state = {}
    rows = []
    for path in sorted(REPORTS.glob("*.md")):
        if path.stem.startswith("digest-"):
            continue
        rows.append(parse_report(path, state.get(path.stem, {}).get("title", "")))

    counts = Counter(repo["verdict"] for row in rows for repo in row["repos"])
    pending_count = sum(len(row["pending_repos"]) for row in rows)
    unique = {v: len({r["name"].lower() for row in rows for r in row["repos"]
                       if r["verdict"] == v}) for v in VERDICTS}
    verdicts_by_repo = defaultdict(set)
    for row in rows:
        for repo in row["repos"]:
            verdicts_by_repo[repo["name"].lower()].add(repo["verdict"])

    def conflict(repo):
        others = sorted(verdicts_by_repo[repo["name"].lower()] - {repo["verdict"]})
        return f" · also {', '.join(others)} elsewhere" if others else ""

    lines = [
        "# Next New Thing — Repo Recommendations",
        "",
        f"Auto-generated from `reports/` by `scripts/summary.py`. Last run: {date.today().isoformat()}.",
        "",
        f"**Totals**: {counts['INCLUDE']} INCLUDE · {counts['TRIAL']} TRIAL · "
        f"{counts['SKIP']} SKIP · {pending_count} pending eval",
        "",
        "Totals are report/repo/verdict entries from "
        f"{len(rows)} per-video reports; repeated eval blocks are deduplicated. "
        f"Unique repos: {unique['INCLUDE']} INCLUDE · {unique['TRIAL']} TRIAL · "
        f"{unique['SKIP']} SKIP. A repo can appear under more than one verdict "
        "when reports disagreed; those entries are flagged. Digests are "
        "summaries, not a second source of truth. Pending means auto-extracted "
        "with no explicit verdict in that report.",
        "",
    ]

    for verdict in VERDICTS:
        lines += [f"## {verdict}", ""]
        entries = [(repo, row) for row in rows for repo in row["repos"]
                   if repo["verdict"] == verdict]
        entries.sort(key=lambda item: (item[0]["name"].lower(), item[1]["vid"]))
        if not entries:
            lines.append("_(none)_")
        for repo, row in entries:
            desc = f" — {repo['desc']}" if repo["desc"] else ""
            lines.append(f"- [{repo['name']}]({repo['url']}){desc}{conflict(repo)}")
            lines.append(
                f"  - Report: `reports/{row['vid']}.md` · "
                f"Video: https://youtu.be/{row['vid']} · *{row['title']}*")
        lines.append("")

    lines += ["## Pending eval", ""]
    pending_rows = [row for row in rows if row["pending_repos"]]
    if not pending_rows:
        lines.append("_(none)_")
    for row in pending_rows:
        names = ", ".join(
            f"[{repo['name']}](https://github.com/{repo['name']})"
            for repo in row["pending_repos"])
        lines.append(
            f"- `reports/{row['vid']}.md` — {row['title']} "
            f"({len(row['pending_repos'])} unevaled): {names}")
    lines.append("")

    OUT.write_text("\n".join(lines))
    print(f"Wrote {OUT} — {len(rows)} videos, INCLUDE={counts['INCLUDE']} "
          f"TRIAL={counts['TRIAL']} SKIP={counts['SKIP']} PENDING={pending_count} "
          f"(unique INCLUDE={unique['INCLUDE']} TRIAL={unique['TRIAL']} SKIP={unique['SKIP']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
