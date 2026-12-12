## wrong-nebula/forma

- **Functionality:** Pure-Rust rewrite of headless Blender built for AI agents; 3D B-rep modeling engine with CLI and MCP server; chains operations in pipe language (box, bevel, shell, cut) with named edge selection; software renderer for four-view previews and blueprints without GPU.
- **Signals:** 2912★ · Rust · pushed 2026-12-03 · license GPL-3.0 · not archived
- **Fit:** TRIAL — AI-agent-native 3D modeling; test Rust CLI and MCP server integration for publishing pipeline visual content; rough effort ~4-5 hours; could plug into AI-content generation for thumbnails or diagrams.
- **Verdict:** TRIAL — sandbox test for AI agent 3D modeling workflow; test Rust CLI and MCP server integration; rough effort ~4-5 hours; could plug into publishing pipeline for visual content generation.
# Forma: A Rust 3D Modeler Where AI Agents Select Edges by Name

- **Channel**: Github Awesome (@GithubAwesome)
- **Published**: 2026-12-03T04:55:46+00:00
- **Video**: https://www.youtube.com/shorts/VQ5SGHEr8mg

## Description

Forma is a pure-Rust reimplementation of headless Blender's modeling, booleans and preview, built for AI agents. Instead of Python, you chain operations in a pipe language, like box, bevel, shell, cut, and pick edges by name, such as top rim, instead of vertex indices. A software renderer makes four-view previews and dimensioned blueprints with no GPU. 

https://github.com/wrong-nebula/forma

## Transcript

[transcript unavailable: 
Could not retrieve a transcript for the video https://www.youtube.com/watch?v=VQ5SGHEr8mg! This is most likely caused by:

YouTube is blocking requests from your IP. This usually is due to one of the following reasons:
- You have done too many requests and your IP has been blocked by YouTube
- You are doing requests from an IP belonging to a cloud provider (like AWS, Google Cloud Platform, Azure, etc.). Unfortunately, most IPs from cloud providers are blocked by YouTube.

There are two things you can do to work around this:
1. Use proxies to hide your IP address, as explained in the "Working around IP bans" section of the README (https://github.com/jdepoix/youtube-transcript-api?tab=readme-ov-file#working-around-ip-bans-requestblocked-or-ipblocked-exception).
2. (NOT RECOMMENDED) If you authenticate your requests using cookies, you will be able to continue doing requests for a while. However, YouTube will eventually permanently ban the account that you have used to authenticate with! So only do this if you don't mind your account being banned!

If you are sure that the described cause is not responsible for this error and that a transcript should be retrievable, please create an issue at https://github.com/jdepoix/youtube-transcript-api/issues. Please add which version of youtube_transcript_api you are using and provide the information needed to replicate the error. Also make sure that there are no open issues which already describe your problem!]

## Auto-extracted repos

- **wrong-nebula/forma** — 2912★ · Rust · pushed 2026-12-03 · license GPL-3.0
  - A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server
  - https://github.com/wrong-nebula/forma

## Agent eval

<!-- For each repo: functionality (1-2 sentences), stats, and a recommendation: 
     INCLUDE (install/adapt now) / TRIAL (worth testing) / SKIP (with reason). 
     Tie recommendations to this environment: Bun/TS + Python stack, Zo automations, 
     trading bot, publishing pipeline. -->

### wrong-nebula/forma — https://github.com/wrong-nebula/forma

- **Functionality:** Pure-Rust 3D B-rep modeling engine, CLI, and MCP server — a headless Blender rewrite built for AI agents; operations chained via pipe language (box, bevel, shell, cut) with named-edge selection; software renderer for GPU-free four-view previews and blueprints. 2,912★, Rust, GPL-3.0, pushed 2026-12-03, not archived.
- **Fit:** AI-agent-native 3D modeling; MCP server enables direct agent control. Could plug into publishing pipeline for programmatic 3D asset generation, or Zo automations for AI-driven CAD workflows. GPL-3.0 requires copyleft consideration for integration.
- **Verdict:** TRIAL — sandbox test MCP server integration with Zo agent stack; test CLI for batch 3D asset generation; rough effort ~5-8 hours. GPL-3.0 limits direct embedding; evaluate as external service via MCP.

### wrong-nebula/forma — https://github.com/wrong-nebula/forma

- **Functionality:** Pure-Rust rewrite of headless Blender built for AI agents; 3D B-rep modeling engine, CLI, and MCP server; chains operations in pipe language (box, bevel, shell, cut, pick edges by name); software renderer with four-view previews and dimensioned blueprints; no GPU required. 2,912★, Rust, GPL-3.0, pushed 2026-12-03, not archived.
- **Fit:** AI-agent 3D modeling pipeline; Rust CLI could integrate with Zo automations for generative design or visual content creation. GPL-3.0 copyleft requires source sharing if modified and distributed. Could plug into publishing pipeline for visual assets but requires Rust toolchain.
- **Verdict:** TRIAL — sandbox test for AI agent 3D modeling workflow; test Rust CLI integration with sample models; rough effort ~4-5 hours. Potential to plug into publishing pipeline for visual content generation, but GPL-3.0 copyleft and Rust toolchain overhead limit immediate adoption.

### wrong-nebula/forma — https://github.com/wrong-nebula/forma

- **Functionality:** Pure-Rust rewrite of headless Blender built for AI agents; 3D B-rep modeling engine, CLI, and MCP server; chains operations in pipe language (box, bevel, shell, cut, pick edges by name); software renderer makes four-view previews and dimensioned blueprints with no GPU. 2,912★, Rust, GPL-3.0, pushed 2026-12-03, not archived.
- **Fit:** AI agent 3D modeling workflow; experimental Rust CLI integration; could plug into publishing pipeline for visual content generation; GPL-3.0 copyleft; rough effort to build and integrate Rust CLI.
- **Verdict:** TRIAL — sandbox test for AI agent 3D modeling workflow; test Rust CLI integration with publishing pipeline; rough effort ~4-5 hours. Potential value for visual content but heavy Rust/Blender dependency overhead.

### wrong-nebula/forma — https://github.com/wrong-nebula/forma

- **Functionality:** Pure-Rust rewrite of headless Blender built for AI agents; 3D B-rep modeling engine with CLI and MCP server; agents chain operations via pipe language (box, bevel, shell, cut, pick edges by name); software renderer for GPU-free previews and blueprints. 2,912★, Rust, GPL-3.0, pushed 2026-12-03, not archived.
- **Fit:** AI-agent-native 3D modeling; GPL-3.0 copyleft restricts embedding; MCP server enables agent integration; could plug into publishing pipeline for AI-generated visual content; Rust CLI callable from Python/Bun.
- **Verdict:** TRIAL — sandbox test for AI agent 3D modeling workflow; test Rust CLI + MCP server integration with Zo automations; rough effort ~4-5 hours. GPL-3.0 requires source disclosure if distributed.

### wrong-nebula/forma

- **Functionality:** Pure-Rust rewrite of headless Blender built for AI agents; 3D B-rep modeling engine with CLI and MCP server for agent-driven 3D modeling.
- **Fit:** Could enable AI-agent-driven 3D content generation for publishing pipeline; GPL-3.0 license requires source disclosure.
- **Verdict:** TRIAL — sandbox test for AI agent 3D modeling workflow; test Rust CLI integration; rough effort ~4-5 hours; could plug into publishing pipeline for visual content.
