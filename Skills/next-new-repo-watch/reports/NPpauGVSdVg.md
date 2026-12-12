# Atlas  — Find Out Which AI Agent Broke Your Code

- **Channel**: The Next New Thing (Andrew Warner)
- **Published**: 2026-12-08T19:15:15+00:00
- **Video**: https://www.youtube.com/shorts/NPpauGVSdVg

## Description

Link to the Resource Vault: https://thenextnewthing.ai/Resources
(There is also a clickable link in my bio)

Link to the full video: https://www.youtube.com/watch?v=pnZh5PAF3VE

Atlas is an open-source control layer for AI engineering teams. It records the sessions your team runs in coding agents like Claude Code and Codex and links each one to the commit it produced. When something breaks, you can see whose agent caused it and exactly what that agent was told. Git already has git blame, which shows the commit that last changed each line. Atlas takes it one step further upstream: beyond which line changed and which pull request it came from, you can see why, meaning the prompt and the misconception that led the agent there. You can track and query the changes from multiple coding agents in one place, which makes it a powerful way to improve how your team works with AI.

#Atlas #AIAgents #ClaudeCode #Codex #GitBlame #DevTools #OpenSource #GitHub 

🔗 GitHub: https://github.com/tryatlas/atlas
🔗 Website: https://www.tryatlas.cc/

## Transcript

Atlas records the sessions your team runs in coding agents like Cloud Code and Codex and links each one to the commits it produced. Basically, if something breaks, you can then see whose agent caused it and what that agent was told to lead to the breakage. >> Yeah, it's nice. There there's this concept in Git called Git blame, which is where did every line of the repository, where did it come from? What was the commit that created this line or that changed this line most recently? So this kind of fits with that, but it it brings it one more level upstream to say, okay, great, we know which line it was and where it came from. Here was the pull request. But but why? What was the thinking in the agent that that created that? What was the misconception? It's going to be a pretty impactful way to to really improve your process. >> Download it in the link in the bio.

## Auto-extracted repos

- **tryatlas/atlas** — 9064★ · TypeScript · pushed 2026-12-09 · license Apache-2.0
  - Source control for agents. Use multiple coding agents, track their changes and query them in one place
  - https://github.com/tryatlas/atlas

## Agent eval

<!-- For each repo: functionality (1-2 sentences), stats, and a recommendation: 
     INCLUDE (install/adapt now) / TRIAL (worth testing) / SKIP (with reason). 
     Tie recommendations to this environment: Bun/TS + Python stack, Zo automations, 
     trading bot, publishing pipeline. -->

## Agent eval

- **tryatlas/atlas** — INCLUDE (install/adapt now): Source control for AI agents (9K★, TypeScript, Apache-2.0). Critical for tracking agent changes and commits in Zo automations; adapt as the central repo for agent version control.
