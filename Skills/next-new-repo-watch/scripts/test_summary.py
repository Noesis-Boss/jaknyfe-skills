#!/usr/bin/env python3
"""Regression tests for verdict formats found in next-new-repo-watch reports."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from summary import parse_text  # noqa: E402


def verdicts(text):
    row = parse_text(text, "fixture", "Fixture")
    return {(r["name"], r["verdict"]) for r in row["repos"]}, row


def test_formats_and_traps():
    text = """# Fixture

## Auto-extracted repos

- **acme/pending** — 1 star
  - Not evaluated
  - https://github.com/acme/pending
- **jdepoix/youtube-transcript-api** — dependency
  - Transcript helper

## Agent eval

<!-- INCLUDE (install/adapt now) / TRIAL (worth testing) / SKIP (with reason). -->

### acme/bold
- **Recommendation**: **INCLUDE** — yes

### acme/colon-bold
- **Recommendation:** **SKIP** — no

## acme/fit — https://github.com/acme/fit
- **Fit:** INCLUDE — yes
- **Verdict:** INCLUDE — repeated block, same verdict

- **acme/inline** — INCLUDE (install/adapt now): yes
- **acme/same-line** — Functionality: x. Recommendation: TRIAL (test it).
- **Closed Product** — no repo found → SKIP.

### acme/heading-inline — TRIAL

### INCLUDE

1. **acme/grouped** — yes

### acme/fork-trap
- Functionality: Consider https://github.com/other/fork instead.
- Recommendation: SKIP — stale

### Piano — N/A-repo
- **owner/repo** — N/A-repo
- **Verdict:** SKIP — closed

Recommendation: TRIAL — this prose has no repo of its own in range
"""
    # The final prose line is within sixty lines of acme/fork-trap, so do
    # not use it as a no-repo assertion; remove it for this fixture.
    text = text.rsplit("\nRecommendation: TRIAL", 1)[0]
    got, row = verdicts(text)
    assert got == {
        ("acme/bold", "INCLUDE"),
        ("acme/colon-bold", "SKIP"),
        ("acme/fit", "INCLUDE"),
        ("acme/inline", "INCLUDE"),
        ("acme/same-line", "TRIAL"),
        ("acme/heading-inline", "TRIAL"),
        ("acme/grouped", "INCLUDE"),
        ("acme/fork-trap", "SKIP"),
    }, got
    assert [r["name"] for r in row["pending_repos"]] == ["acme/pending"]


def test_conflicts_are_preserved():
    got, _ = verdicts("""### acme/disputed
- Recommendation: INCLUDE — first pass

### acme/disputed
- Recommendation: SKIP — repeated eval disagreed
""")
    assert got == {("acme/disputed", "INCLUDE"), ("acme/disputed", "SKIP")}


def test_single_repo_after_auto_block():
    got, _ = verdicts("""## Auto-extracted repos

- **acme/solo** — 1 star
  - Solo repo
  - https://github.com/acme/solo

## Agent eval

- **Recommendation: INCLUDE** - acme/solo is useful.
""")
    assert got == {("acme/solo", "INCLUDE")}


if __name__ == "__main__":
    test_formats_and_traps()
    test_conflicts_are_preserved()
    test_single_repo_after_auto_block()
    print("summary parser tests passed")
