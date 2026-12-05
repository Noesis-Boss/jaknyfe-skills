# AI Memory  — One Shared Memory for Claude Code, Codex, and Cursor

- **Channel**: The Next New Thing (Andrew Warner)
- **Published**: 2026-12-04T21:30:12+00:00
- **Video**: https://www.youtube.com/shorts/xbZtRbHrXos

## Description

Link to the Resource Vault: https://thenextnewthing.ai/Resources
(There is also a clickable link in my bio)

Link to the full video: https://www.youtube.com/watch?v=BrBQRNIDRS8

AI Memory is a free, open-source long-term memory system for AI coding agents. Many of us jump between Claude Code, Codex, Cursor, Grok, and Devin, often on more than one computer, and every switch means losing context. AI Memory keeps one shared set of memory files that all your agents can read. Start a task in one tool, pick it up in another model on a different machine, and as long as it can reach the files, it knows what happened before. No more asking one agent to find a conversation you actually had with a different agent on your other computer. It makes handing work off between agent vendors simple.

#AIMemory #ClaudeCode #Codex #Cursor #AIAgents #OpenSource #AITools #GitHub 

🔗 GitHub: https://github.com/akitaonrails/ai-memory

## Transcript

[transcript unavailable: 
Could not retrieve a transcript for the video https://www.youtube.com/watch?v=xbZtRbHrXos! This is most likely caused by:

YouTube is blocking requests from your IP. This usually is due to one of the following reasons:
- You have done too many requests and your IP has been blocked by YouTube
- You are doing requests from an IP belonging to a cloud provider (like AWS, Google Cloud Platform, Azure, etc.). Unfortunately, most IPs from cloud providers are blocked by YouTube.

There are two things you can do to work around this:
1. Use proxies to hide your IP address, as explained in the "Working around IP bans" section of the README (https://github.com/jdepoix/youtube-transcript-api?tab=readme-ov-file#working-around-ip-bans-requestblocked-or-ipblocked-exception).
2. (NOT RECOMMENDED) If you authenticate your requests using cookies, you will be able to continue doing requests for a while. However, YouTube will eventually permanently ban the account that you have used to authenticate with! So only do this if you don't mind your account being banned!

If you are sure that the described cause is not responsible for this error and that a transcript should be retrievable, please create an issue at https://github.com/jdepoix/youtube-transcript-api/issues. Please add which version of youtube_transcript_api you are using and provide the information needed to replicate the error. Also make sure that there are no open issues which already describe your problem!]

## Auto-extracted repos

- **akitaonrails/ai-memory** — 16777★ · Rust · pushed 2026-12-05 · license MIT
  - Solution for long term memory for agent coding CLIs and to facilitate handoff between different agent vendors
  - https://github.com/akitaonrails/ai-memory

## Agent eval

- **akitaonrails/ai-memory** — Long-term shared memory layer for AI coding agents (Claude Code, Codex, Cursor, etc.) enabling cross-tool, cross-machine context handoff without vendor lock-in. 16777★ · Rust · MIT · pushed 2026-12-05 · not archived.
  - **Recommendation: INCLUDE** — Directly implements the "don't become AI's assistant" philosophy; plugs into Zo automations (persistent agent memory), trading bot (trade rationale memory), and publishing pipeline (draft continuity). Install as a skill or sidecar service.
