# Can Claude Opus 5.6 Actually Do Your Work?

- **Channel**: The Next New Thing (Andrew Warner)
- **Published**: 2026-12-22T22:01:46+00:00
- **Video**: https://www.youtube.com/watch?v=ts-44mgiTxg

## Description

Link to Resources: https://thenextnewthing.ai/my-resources
Sponsored by Hyperagent — Join the early access waitlist at: http://short.thenextnewthing.ai/hyperagent-multiplayer
Andrew Warner and Adam put Claude Opus 5.6 to the test, comparing its coding, design, 3D modeling, and agent capabilities against Astra 6.3 and Gemini 4 Neon.

Is Claude Opus 5.6 the new AI model to beat? Andrew shares real-world experiments, including creating explainer videos, building 3D models, cloning software, improving code performance, and generating complete games. They also explore its strengths, limitations, speed, autonomy, and how different AI models can work together.

Videos & Links Featured:

1. Dan Fein's Post: https://x.com/dfeinition/status/2135098550564348191
2. I Tested Opus 5.6 – Full Breakdown vs Astra 6.3 & Gemini 4 Neon: https://www.youtube.com/watch?v=OMM7JFrMXQM&t=784s
3. How Is This the Same AI?: https://www.youtube.com/watch?v=5vi4xNwRLQo&t=157s
4. Can Sonnet 5.6 Beat Opus for Most Coding?: https://www.youtube.com/watch?v=7ID1BI4H1wM&t=566s
5. Opus Is Back on Top?: https://www.youtube.com/watch?v=ezKv7ToxU60&t=1090s
6. I Built Two Games With Claude Opus 5.6: https://www.youtube.com/watch?v=8uLH3ik23T0&t=690s

00:00 – Claude Opus 5.6 is here
00:48 – AI-generated explainer videos
02:48 – Opus vs. Astra: Web design
06:30 – Claude as a proactive AI agent
09:26 – Building a Devin alternative
13:20 – 3D modeling with AI
16:45 – Testing AI decision-making
20:00 – Improving code performance
21:45 – Opus 5.6 speed and autonomy
24:20 – Max mode and token usage
25:20 – Permission and approval issues
27:20 – Building a complete basketball game
30:00 – Creating polished projects
30:40 – Final verdict: Opus vs. Astra
32:00 – Making AI models work together

👉 Media/Sponsorship Inquiries: https://thenextnewthing.ai/l/sponsor
👉 Join us: https://thenextnewthing.ai/

## Transcript

[transcript unavailable: Could not retrieve a transcript for the video https://www.youtube.com/watch?v=ts-44mgiTxg! This is most likely caused by:

YouTube is blocking requests from your IP. This usually is due to one of the following reasons:

- You have done too many requests and your IP has been blocked by YouTube
- You are doing requests from an IP belonging to a cloud provider (like AWS, Google Cloud Platform, Azure, etc.). Unfortunately, most IPs from cloud providers are blocked by YouTube.

There are two things you can do to work around this:

1. Use proxies to hide your IP address, as explained in the "Working around IP bans" section of the README (https://github.com/jdepoix/youtube-transcript-api?tab=readme-ov-file#working-around-ip-bans-requestblocked-or-ipblocked-exception).
2. (NOT RECOMMENDED) If you authenticate your requests using cookies, you will be able to continue doing requests for a while. However, YouTube will eventually permanently ban the account that you have used to authenticate with! So only do this if you don't mind your account being banned!

If you are sure that the described cause is not responsible for this error and that a transcript should be retrievable, please create an issue at https://github.com/jdepoix/youtube-transcript-api/issues. Please add which version of youtube_transcript_api you are using and provide the information needed to replicate the error. Also make sure that there are no open issues which already describe your problem!]

## Auto-extracted repos

(none auto-extracted — read the transcript above and identify repo names, then search GitHub)

## Agent eval

### Repo evaluations (based on video topics):

**diggerhq/opencomputer** — Functionality: An open-source, faster Devin alternative for AI agents. Provides a cloud computer for AI agents to run tasks. · Signals: 2133★ · TypeScript · Apache 2.0 · pushed 2026-12-23 · Not archived · Recommendation: **TRIAL** — worth testing as a Devin alternative in Zo automations; integrates with agent workflows but requires self-hosting setup.

**useagenthq/useagent** — Functionality: Open-source AI coworkers that run Claude Code, Codex or OpenCode in their own cloud computers. Takes work from Slack, web, or schedule and asks before opening PRs or changing apps. Self-hostable. · Signals: 1021★ · TypeScript · AGPL 3.0 · pushed 2026-12-22 · Not archived · Recommendation: **TRIAL** — self-hostable AI agent team for Zo automations; good for local-first agent teams on macOS/Windows/Linux; test in sandbox before production use.

**TabbyML/tabby** — Functionality: Self-hosted AI coding assistant for JetBrains, VS Code, and Neovim. Provides code completion, chat, and agent capabilities locally. · Signals: 33918★ · Rust · Other · pushed 2026-06-30 · Not archived · Recommendation: **INCLUDE** — excellent self-hosted coding assistant for Bun/TS + Python stack; integrates directly with Zo automations for code suggestions and editing; immediate value for development workflow.

**yihui-dev/awesome-opus5-5-videos** — Functionality: Curated collection of viral videos made with Claude Opus 5.5, with prompts behind them. Updated regularly as a reference for Opus capabilities. · Signals: 18105★ · MIT License · pushed 2026-12-22 · Not archived · Recommendation: **INCLUDE** — valuable reference repository for understanding Opus 5.5/5.6 capabilities; ties directly to the video's subject matter; useful for prompt engineering and capability mapping.

**naakaarafr/AI-Game-Builder** — Functionality: Python system using CrewAI and Google Gemini that automatically generates complete Pygame games from text descriptions. Features intelligent quota handling, exponential backoff, and multi-agent collaboration. · Signals: 2★ · Python · MIT · pushed 2025-06-07 · Not archived · Recommendation: **SKIP** — very low stars (2) and last push over a year ago; not mature enough for production use; may be interesting as a sandbox experiment but offers little practical value.

**ruvnet/swarm-world** — Functionality: Ai Game Builder in C#. A game development framework with TypeScript/Apache-2.0 license. · Signals: 25★ · C# · MIT · pushed 2025-07-12 · Not archived · Recommendation: **TRIAL** — modest star count suggests emerging framework; worth testing as a game dev foundation for Zo publishing pipeline; integrates with TypeScript workflows.

**AmusantAI/Amusant3d** — Functionality: 3D modeling AI in HTML. · Signals: 0★ · HTML · MIT · pushed 2026-12-11 · Not archived · Recommendation: **SKIP** — zero stars, no meaningful activity; not a viable 3D modeling solution; skip.

**dgreenheck/tidewater** — Functionality: Coastal town built with Opus 5.5. Demonstrates Opus 5.5's 3D world modeling and generation capabilities. · Signals: 1568★ · JavaScript · MIT · pushed 2026-09-25 · Not archived · Recommendation: **TRIAL** — interesting showcase of Opus 3D capabilities; worth sandbox testing to understand model strengths; ties to video's 3D modeling segment.

**achimala/TheLongSilence** — Functionality: Space exploration game built by Claude Opus 5. · Signals: 528★ · JavaScript · MIT · pushed 2026-09-03 · Not archived · Recommendation: **TRIAL** — game dev demo using Opus; worth exploring as a reference for game-building capabilities; may inspire Zo automations for game prototyping.

**Fission-AI/OpenSpec** — Functionality: Spec-driven development (SDD) for AI coding assistants. Defines specs for AI assistant behavior and capabilities. · Signals: 77684★ · TypeScript · MIT · pushed 2026-12-23 · Not archived · Recommendation: **INCLUDE** — high-impact spec framework for AI coding assistants; directly applicable to Zo automations and Bun/TS stack; establishes consistent assistant behavior.

- For each repo: functionality (1-2 sentences), stats, and a recommendation: INCLUDE (install/adapt now) / TRIAL (worth testing) / SKIP (with reason). Tie recommendations to this environment: Bun/TS + Python stack, Zo automations, trading bot, publishing pipeline.