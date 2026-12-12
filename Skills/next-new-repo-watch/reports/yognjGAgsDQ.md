# GitHub Trending Today - firefox, video-subtitle-remover, FreeHand & More | #186

- **Channel**: GitHub Trending Digest (@GitHubTrendingDigest)
- **Published**: 2026-12-08T20:00:39+00:00
- **Video**: https://www.youtube.com/watch?v=yognjGAgsDQ

## Description

Today's GitHub Trending Digest dives into Mozilla's newly opened Firefox repository, an AI-powered subtitle remover, Microsoft's experimental FreeHand UI, and 20+ more trending open source projects you should know about.

Timestamped Project List

00:00 - Intro
00:04 - firefox - https://github.com/mozilla-firefox/firefox
01:01 - no-ai-slop - https://github.com/petergyang/no-ai-slop
01:43 - laya-mlx - https://github.com/mizorewww/laya-mlx
02:53 - video-subtitle-remover - https://github.com/YaoFANGUK/video-subtitle-remover
03:55 - libros-programacion-gratis - https://github.com/midudev/libros-programacion-gratis
04:57 - react-mosaic - https://github.com/nomcopter/react-mosaic
05:55 - dimos - https://github.com/dimensionalOS/dimos
07:04 - jQuery-Mask-Plugin - https://github.com/igorescobar/jQuery-Mask-Plugin
08:02 - antigravity-sdk-python - https://github.com/google-antigravity/antigravity-sdk-python
09:06 - ReMe - https://github.com/agentscope-ai/ReMe
10:11 - agnes-harness - https://github.com/AgnesAI-Labs/agnes-harness
11:12 - dev-blog - https://github.com/nixzhu/dev-blog
12:16 - OSCP - https://github.com/0xsyr0/OSCP
13:21 - uilayouts - https://github.com/ui-layouts/uilayouts
14:16 - open-headunit - https://github.com/andreknieriem/open-headunit
15:18 - kactl - https://github.com/kth-competitive-programming/kactl
16:24 - OpenBidKit_Yibiao - https://github.com/FB208/OpenBidKit_Yibiao
17:23 - Pentest-Swarm-AI - https://github.com/Armur-Ai/Pentest-Swarm-AI
18:29 - obsidian-local-rest-api - https://github.com/coddingtonbear/obsidian-local-rest-api
19:36 - Strata - https://github.com/Niko1221/Strata
20:29 - FreeHand - https://github.com/microsoft/FreeHand
21:33 - mflux - https://github.com/mflux-community/mflux
22:36 - TorchLeet - https://github.com/Exorust/TorchLeet
23:28 - 2ship2harkinian · GitHub - https://github.com/2ship2harkinian/2ship2harkinian
24:22 - blur-my-shell - https://github.com/aunetx/blur-my-shell

#GitHubTrending #OpenSource #DevTools #AI #Programming

## Transcript

Here are 25 repos that are making noise on GitHub today. Let's start. [music] Do you ever read AI generated writing and instantly know it's AI because of [music] phrases like it's not X, it's Y. No AI Slop [music] with nearly 14,000 stars removes 20 plus patterns of AI Slop from any piece [music] of writing. You can install it as a skill into ChatGPT, [music] Claude Code, or Codex and then just paste your text with the slash no AI Slop command. It cleans out the clichés while preserving your personal voice and even lists what it changed so your writing sounds like you, [music] not like a robot. Ever tried to remove hard-coded subtitles from a video only to end up with blurry boxes where the text used to be. Video subtitle remover [music] with almost 15,000 stars and yes, the README is in Chinese but I'll translate the key [music] parts for you. Aims to fix that. The tool uses AI to detect subtitle regions [music] and fill them with non-adjacent pixel reconstruction. So the background is rebuilt naturally and the resolution stays lossless. You can manually set subtitle positions, [music] automatically remove all text from a full video or [music] batch process images to erase watermarks. It even integrates with a subtitle extractor [music] which lets you save the original text before removal and everything runs locally [music] with no third-party API required. Ever wished you could peek inside the source code of the browser you use every day. Firefox with nearly 15,000 stars offers exactly It's the official repository from the Mozilla Foundation, [music] and it's not just for browsing. The code is open for anyone to dive into, [music] from fixing bugs to adding features. The main issue tracker is Bugzilla, and all the development docs live in the Firefox source docs. If you get stuck, you can ask questions on the Mozilla Matrix chat. It's a huge project, but the structure is clear, [music] making it a fantastic learning resource for understanding how a real-world browser engine and UI are built. [music] Whether you're a contributor or just curious, it's a smart move to explore this [music] one. Tired of spinning up a full language model just to pick an option or judge true or false? Leia MLX with [music] almost 7,200 stars runs Leia type decision models natively on Apple Silicon. Instead of generating tokens, it answers constrained questions [music] with calibrated probabilities from a single bidirectional forward pass. No PyTorch, no [music] Transformers, no Cloud API, and no JSON to parse. You install the package, [music] load a model, and call predict with your text and a set of criteria. It's built for short decisions like routing a support ticket [music] or validating a claim. Benchmarks show a 13.4 millisecond median for short [music] English decisions and 7.4 milliseconds with the multilingual checkpoint [music] on an M3 Max. For fast, structured predictions without generative overhead, it's worth a look. Ever tried to find [music] free programming books in Spanish and ended up with dead links and random blog posts. With almost 6,400 [music] stars, and the whole catalog is in Spanish. Libros Programación Gratis is a living library built to fix that. [music] It collects 308 free books and guides across 42 sections, from fundamentals and web development [music] to languages, frameworks, databases, and even AI and data. The website is called librosgratis.dev, [music] and the repo keeps the same list in the README and in a TypeScript [music] data file. So it is easy to search, review, and suggest changes from GitHub. If you learn better in Spanish, this is a clean starting point. You can browse by topic and find a book without digging through old forum threads. Ever wished your web app could have resizable panels that users can drag around like an IDE? React Mosaic, with almost 5,000 stars, [music] brings that tiling window manager experience straight to React. It's inspired by i3 and IDE layouts. You can split your screen into rows or columns, [music] then let users drag to resize and rearrange each tile. The library handles all the complex layout logic for you. You just provide a render function for [music] each tile. Everything stays responsive, and the layout state is easy to save. It works with TypeScript and integrates smoothly with existing React projects. If you've ever struggled to build a customizable dashboard, this is a solid foundation. Ever wished [music] you could command a robot, drone, or quadruped in plain English [music] instead of wrestling with code built for each device. Dimensional, with almost [music] 5,000 stars, aims to be the agentic operating system for physical space. gives your agent a runtime and software development [music] kit for robotics primitives like navigation, manipulation, perception, and spatial memory across humanoids, drones, and manipulators. [music] Your agent can call those primitives in real time or lean on learned policies [music] from large models. It supports multiple agents that take in physical input from cameras, lidar, and actuators. [music] You get teleoperation and data management tools [music] for collecting data and training policies, either as hosted services [music] or locally. If you want one layer for commanding real hardware and building physical agents, this is worth a look. Tired of wrestling with form validation just to get a phone number or date in [music] the right format? jQuery Mask plugin, with almost 5,000 stars, [music] is here to make masks on form fields and HTML elements a breeze. You can simply use data mask attributes [music] in your HTML, like data mask for phone numbers, [music] and it automatically applies the masking. It's lightweight, around 2 kilobytes, and [music] supports dynamic elements, so even if you add fields later, they get masked too. [music] It even works with React, Angular, and Zepto. Check out the docs [music] to see all the cool features like reverse masks for numeric [music] fields and optional digits. It's the simplest way to ensure consistent [music] input formatting on your forms. Building an AI agent is until you spend more time wiring state, [music] security, and the agentic loop than improving what it actually does. The Google Antigravity SDK for Python with almost 4,500 [music] stars aims to take that infrastructure work off your plate. [music] It wraps Antigravity and Gemini in a stateful layer that abstracts the agent [music] loop so you focus on your agent's behavior instead of its plumbing. Install it from the Python package index with pip install Google Antigravity. Since the compiled runtime binary ships in the platform-specific [music] wheels, a hello world example shows the quick start [music] and you can export your Gemini API key, then run [music] that example. It also supports authentication for the Gemini Enterprise agent [music] platform, formerly Vertex AI. Ever wish your AI agent could remember what happened yesterday without stuffing every detail into the prompt? [music] Memory Scope with almost 4,000 stars is a local first memory [music] kit built to solve that. It turns conversations and resources into ordinary markdown files [music] that you and your agents can read, edit, search, and link together. Because the durable memory lives as files, different agents can share one workspace [music] while you keep control. The proactive runtime schedules tasks from events [music] or a cron expression. Hands work to an agent runtime then records results and reminders [music] back into that workspace. Indexes and generated metadata are rebuildable, so the plain files [music] stay the source of truth. It is a practical way to give agents long-term without locking your knowledge inside [music] a black box. Ever tried to take an AI agent into a real customer deployment [music] and watched it fall apart on approvals, messy systems, and site-specific [music] details? Agnes Harness with almost 4,000 stars is built for that gap. [music] It is a pluggable agent harness for forward-deployed engineering. The model stays the brain while the harness handles memory, [music] tools, and the workflow around it. Each deployment can become a reusable plugin [music] so your team is not rebuilding the same integration at every customer site. It [music] connects models to the systems people already use, keeps the work auditable, and supports source builds if you want to run it yourself. The project is still a developer preview, so expect rough edges. If you ship AI into business workflows, it is worth a look. Ever fall down a rabbit hole trying to understand iOS internals [music] only to find scattered notes and half-finished translations? Dev Blog with almost 4,000 stars is a Chinese collection of translations, development lessons, [music] and study notes. And yes, most posts are in Chinese, [music] but the topics are clear enough to follow. It gathers deep divies on auto layout, Grand [music] Central Dispatch, Swift, Objective-C, Node and MongoDB, state machines, caching, and even parser combinators. [music] Think of it as a curated reading list from one developer's learning journey. You can browse by topic, [music] study the explanations, and use the notes as a starting point for your own projects. It is not a library or a framework. [music] It is simply a well organized blog repository that rewards slow reading. Studying for the OSCP exam can feel like drowning in scattered notes, half remembered commands, [music] and techniques you swear you wrote down somewhere. The OSCP cheat sheet repository with almost 4,000 stars is a community maintained reference [music] built to keep those commands and attack paths in one place. It covers [music] the essentials you need during practice and exam prep, and it keeps growing as the certification changes. The author now adds more advanced material, [music] including active directory certificate services abuse and shadow credentials attacks, so you can study beyond the basics. It also reminds you to check [music] the current exam rules since automatic exploitation tools like SQL [music] Map are not allowed. Think of it as a practical study companion, not a replacement [music] for understanding the techniques. Tired of rebuilding the same creative UI blocks from scratch every time you start a new front end project? UI layouts [music] with almost 4,000 stars is a component library built for people who care about [music] how things look and move. It gives you components, animation effects, design tools, and ready to use blocks, all copy [music] and paste style, so nothing is locked behind a package you cannot control. Most pieces rely on Tailwind CSS and motion, and the site includes small helpers like a class [music] merge utility and a media query hook to keep setup quick. It is honestly less of a library and more of a front-end playground. You browse, you grab what fits, you tweak [music] it, and you ship. Many of us have an old Android tablet sitting around [music] and no simple way to run Android Auto on it. Head unit revived with almost 4,000 stars is here to make that happen. It [music] is an Android app that turns your tablet or phone into an Android Auto receiver. This project [music] revives the original head unit work by Michael Reed, giving you a focused way to bring projection [music] into your car. Install the app, connect your device, and use it as a display [music] for supported Android Auto setups. Apple CarPlay support is included as an experimental feature. [music] Keep in mind that newer Android Auto versions can block legacy [music] wireless triggers, so a wired dongle or another supported connection [music] method may be needed. It is a practical project for reusing older hardware. Ever waste time during a contest digging through old notes for a reliable C++ [music] template? Cactile, KTH's competitive [music] programming reference library with nearly 3,700 stars, is a curated set of [music] copy and pasteable C++ code built for algorithmic contests. [music] It packs 25 pages of tested snippets into a browsable PDF while the raw source stays organized in the content folder. The goal is code that is useful, short, fast enough, [music] and easy to modify. It deliberately skips overly generic routines [music] and very common or obscure algorithms since space matters when you print a reference sheet. [music] You can use it as-is or customize the cover and algorithm list to create your own copy. [music] If something is missing or broken, issues and pull requests are welcome. Tired of paying outrageous prices for AI tools that write bid documents? [music] Ye bio simple with almost 4,000 stars and yes, the README is in Chinese, but I'll translate the gist for you. Aims to solve that. [music] It's an open source bid writing assistant that generates technical proposals, creates images, manages a company knowledge base, checks for duplicate content, [music] and even flags items that might get your bid rejected. You can connect any OpenAI compatible API [music] or run local models through Alama and LM Studio. The developer says generating a 110,000 word bid [music] cost only about one yuan in token fees. That's ridiculously affordable and the whole toolkit is completely free to use. [music] Tired of security scanners handing you a list of maybes? Auto Pentest GPT AI with almost 3,500 [music] stars turns those maybes into confirmed proof. A swarm of recon, exploit [music] and report agents test your web apps and REST or GraphQL APIs. Rather than stopping a detection, [music] the agents exploit what they find and build a reproducible proof of concept. [music] Non-LLM verification oracles check the findings so you get real signal instead of scanner [music] noise. It runs on Claude, Gemini, OpenAI compatible models [music] or local Alama. Fail closed scope, egress control, and a full audit trail keep it inside the assets you authorized. Just know the free edition written in Go is still alpha and deliberately caps its most powerful capabilities. Ever wished your scripts, browser [music] extensions, or AI agents could talk directly to your Obsidian vault without messy workarounds? Obsidian local rest API with almost 3,300 stars [music] is a secure authenticated server built to do exactly that. It runs locally [music] and exposes your notes through a rest API so your tools can read, create, [music] patch, and search content. It also speaks the model context protocol, letting AI clients like Claude desktop and cursor connect [music] through defined tools and resources. You get signed URLs for attachments, [music] live event streams, and safeguards like throttled failed authentication and conditional rights. The interactive [music] docs walk you through setup, client connections, and extensions. If you want your vault to become a programmable workspace, this is a practical way to start. Ever wanted to run a huge AI model on your old laptop without [music] cloud fees? Strata with nearly 60,000 stars makes that possible. It's a one-click installer for Windows, Linux, and Mac, and it supports all Intel, AMD, NVIDIA, and Apple hardware. [music] You just download the app, pick a model that fits your computer and start chatting locally. No account needed and it's free and open source. [music] You can even use it with your favorite coding tools. Strata handles everything from chat to image work [music] right on your desktop. It's honestly a game changer for privacy [music] and offline productivity. So if you've been waiting for local AI that just works, [music] give Strata a try. Does your AI coding agent [music] keep slowing you down because the harness forces too many steps? Freehand [music] with almost 6,200 stars leaves the decisions to the model. [music] You get one bash tool, a prompt around 200 words, and control over its own context. A small meter tracks context, cost, and time, so nothing sneaks up on you. Compared to Codex, Claude Code, Gemini CLI, Open Code, Pi, and Deep [music] Seek harness, it scored highest on five benchmarks, cost the least in every run, and was fastest on average. That works because freehand trusts a frontier [music] model to manage itself. With weaker models, traditional frameworks are still better, but with newer models, this harness is simpler, [music] cheaper, and faster. If you like letting your model drive, [music] freehand is worth a try. Ever wanted to generate high quality images with the latest AI models [music] without sending your prompts to a cloud service? MFLUX with almost [music] 2,700 stars runs state of the art [music] generative image models locally on your Mac using Apple MLX. It is a line by line port of several popular diffusion and transformer [music] models implemented from scratch in MLX with only the tokenizers [music] borrowed from Hugging Face. That means you get a minimal explicit code base you can inspect and modify. Installation [music] is through UV and the command line tools let you pick a model, set a prompt, [music] width, height, seed, and steps in one go. It is built for people who want fast [music] local experiments on Apple Silicon and full control over their generative workflow. Struggling to prepare for machine learning interviews, especially the PyTorch coding challenges. TorchLeit with almost 2,700 [music] stars offers 68 real problems from companies like Google, Meta, and Anthropic. You get Jupyter Notebooks, an auto grader, [music] and an MCP AI tutor that gives progressive hints without [music] spoiling solutions. The key is to grind through these problems yourself, not rely on GPT for quick answers because deep understanding [music] is the real goal. The AI tutor enforces a no spoilers teaching style, making it perfect for [music] interview prep. It's like LeetCode but specifically for PyTorch. Ever wanted to play classic [music] Zelda games with modern enhancements and performance? Ship to [music] Harkinian with almost 2,600 stars [music] is here to make that happen. This tool lets you run supported copies of the original games with features like higher resolutions, wide screen support, [music] and various quality of life improvements. You just provide your own game files and the tool handles the rest, [music] giving you a vastly improved experience. It's available for Windows, Linux, [music] and macOS so you can enjoy it on your preferred setup. If you're tired of dealing with emulator quirks and want [music] a straightforward way to revisit these classics. This is definitely worth checking [music] out. Ever wished your GNOME desktop had that sleek frosted glass look without switching [music] desktop environments? Blur My Shell with almost 2,500 [music] stars does exactly that for GNOME Shell. It adds blur effects to the top panel, the dash, the overview, menus, [music] notifications, and even app windows. Every blur is made of effects you can tune [music] from a simple blur to liquid glass. You can use static blur, which blurs a copy [music] of the wallpaper once, or dynamic blur that reacts to what's behind it. The panel can even switch off blur when a window touches [music] it. It's a flexible way to give your Linux desktop a modern, polished feel, [music] and it's very easy to install.

## Auto-extracted repos

- **mozilla-firefox/firefox** — 14079★ · JavaScript · pushed 2026-12-09 · license NOASSERTION
  - The official repository of Mozilla's Firefox web browser.
  - https://github.com/mozilla-firefox/firefox
- **petergyang/no-ai-slop** — 14106★ · Python · pushed 2026-09-02 · license MIT
  - Removes 20+ patterns of AI slop from any piece of writing.
  - https://github.com/petergyang/no-ai-slop
- **mizorewww/laya-mlx** — 7151★ · Python · pushed 2026-12-08 · license Apache-2.0
  - Native MLX runtime for Laya typed decision models — 7–14 ms short decisions on M3 Max. No text generation, PyTorch, or cloud API.
  - https://github.com/mizorewww/laya-mlx
- **YaoFANGUK/video-subtitle-remover** — 14087★ · Python · pushed 2026-12-04 · license Apache-2.0
  - 基于AI的图片/视频硬字幕去除、文本水印去除，无损分辨率生成去字幕、去水印后的图片/视频文件。无需申请第三方API，本地实现。AI-based tool for removing hard-coded subtitles and text-like watermarks from videos or Pictures.
  - https://github.com/YaoFANGUK/video-subtitle-remover
- **midudev/libros-programacion-gratis** — 6394★ · TypeScript · pushed 2026-12-08 · license none
  - 📚 Lista de libros sobre programación en Español y gratis
  - https://github.com/midudev/libros-programacion-gratis
- **nomcopter/react-mosaic** — 4805★ · TypeScript · pushed 2026-09-28 · license NOASSERTION
  - A React tiling window manager
  - https://github.com/nomcopter/react-mosaic
- **dimensionalOS/dimos** — 4813★ · Python · pushed 2026-12-09 · license Apache-2.0
  - Dimensional is the agentic operating system for physical space. Command humanoids, quadrupeds, drones, and other hardware platforms in natural language and build multi-agent systems that work seamlessly with physical input (cameras, lidar, actuators).
  - https://github.com/dimensionalOS/dimos
- **igorescobar/jQuery-Mask-Plugin** — 4743★ · JavaScript · pushed 2022-12-07 · license NOASSERTION
  - A jQuery Plugin to make masks on form fields and HTML elements.
  - https://github.com/igorescobar/jQuery-Mask-Plugin
- **google-antigravity/antigravity-sdk-python** — 4491★ · Python · pushed 2026-11-19 · license Apache-2.0
  - A Python library for building AI agents that leverage the full power of Google Antigravity.
  - https://github.com/google-antigravity/antigravity-sdk-python
- **agentscope-ai/ReMe** — 3906★ · Python · pushed 2026-12-09 · license Apache-2.0
  - ReMe: Memory Management Kit for Agents - Remember Me, Refine Me.
  - https://github.com/agentscope-ai/ReMe
- **AgnesAI-Labs/agnes-harness** — 3967★ · TypeScript · pushed 2026-12-09 · license Apache-2.0
  - Agnes Harness: A pluggable agent harness for Forward Deployed Engineering (FDE). Built for trust. Made for the real world.
  - https://github.com/AgnesAI-Labs/agnes-harness
- **nixzhu/dev-blog** — 3899★ · ? · pushed 2024-05-08 · license none
  - 翻译、开发心得或学习笔记
  - https://github.com/nixzhu/dev-blog
- **0xsyr0/OSCP** — 3902★ · PowerShell · pushed 2026-11-22 · license none
  - OSCP Cheat Sheet
  - https://github.com/0xsyr0/OSCP
- **ui-layouts/uilayouts** — 3903★ · TypeScript · pushed 2026-12-08 · license MIT
  - UI Layouts isn’t just a library. It’s your complete front-end universe with components, effects, design tools, and ready-to-use blocks, everything you need to build modern interfaces, faster.
  - https://github.com/ui-layouts/uilayouts
- **andreknieriem/open-headunit** — 3671★ · Kotlin · pushed 2026-12-09 · license AGPL-3.0
  - Headunit App for displaying Android Auto and Apple CarPlay
  - https://github.com/andreknieriem/open-headunit
- **kth-competitive-programming/kactl** — 3660★ · C++ · pushed 2026-11-26 · license none
  - KTH Algorithm Competition Template Library (... eller KTHs AC-tillverkande lapp)
  - https://github.com/kth-competitive-programming/kactl
- **FB208/OpenBidKit_Yibiao** — 3465★ · JavaScript · pushed 2026-12-07 · license AGPL-3.0
  - 开箱即用的AI标书编写工具，标书AI生成工具，投标工具箱、知识库、标书查重、废标项检查，完全开源免费，欢迎使用
  - https://github.com/FB208/OpenBidKit_Yibiao
- **Armur-Ai/Pentest-Swarm-AI** — 3474★ · Go · pushed 2026-12-07 · license AGPL-3.0
  - Open-source autonomous AI pentester (the open-source XBOW alternative). A swarm of recon, exploit and report agents tests web apps and REST/GraphQL APIs, checks findings with non-LLM verification oracles, and runs on Claude, Gemini, OpenAI-compatible or local Ollama models. Go, AGPL-3.0, alpha.
  - https://github.com/Armur-Ai/Pentest-Swarm-AI
- **coddingtonbear/obsidian-local-rest-api** — 3266★ · TypeScript · pushed 2026-11-27 · license MIT
  - A secure REST API and Model Context Protocol (MCP) server for your vault.
  - https://github.com/coddingtonbear/obsidian-local-rest-api
- **Niko1221/Strata** — 58414★ · C++ · pushed 2026-12-08 · license MIT
  - Big AI models on any consumer hardware: one-click install for Windows / Linux / Mac. Strata inference engine supports all Intel, AMD, Nvidia and Apple hardware.
  - https://github.com/Niko1221/Strata
- **microsoft/FreeHand** — 8964★ · Python · pushed 2026-12-09 · license MIT
  - An agent harness that leaves the decisions to the model: one bash tool, a ~200-word prompt, a context the model manages itself, and a meter for context, cost and time. Preset workflows help weaker models but hold frontier ones back; with frontier models, Freehand is better, cheaper and faster than mainstream harnesses.
  - https://github.com/microsoft/FreeHand
- **mflux-community/mflux** — 2697★ · Python · pushed 2026-12-08 · license MIT
  - Apple MLX native implementations of state-of-the-art generative image & video models
  - https://github.com/mflux-community/mflux
- **Exorust/TorchLeet** — 2681★ · Jupyter Notebook · pushed 2026-11-28 · license MIT
  - LeetCode for PyTorch — 65 ML/AI interview problems from real interviews at Google, Meta, Anthropic. Jupyter notebooks, an auto-grader, and an MCP AI tutor.
  - https://github.com/Exorust/TorchLeet
- **2ship2harkinian/2ship2harkinian** — 2575★ · C · pushed 2026-12-01 · license CC0-1.0
  - (no description)
  - https://github.com/2ship2harkinian/2ship2harkinian
- **aunetx/blur-my-shell** — 2456★ · JavaScript · pushed 2026-12-08 · license GPL-3.0
  - Extension that adds a blur look to different parts of the GNOME Shell, including the top panel, dash and overview
  - https://github.com/aunetx/blur-my-shell

## Agent eval

<!-- For each repo: functionality (1-2 sentences), stats, and a recommendation: 
     INCLUDE (install/adapt now) / TRIAL (worth testing) / SKIP (with reason). 
     Tie recommendations to this environment: Bun/TS + Python stack, Zo automations, 
     trading bot, publishing pipeline. -->

## Agent eval

- **mozilla-firefox/firefox** — SKIP: Browser engine (14K★, JS, NOASSERTION). Not relevant to AI/automation workflows.
- **petergyang/no-ai-slop** — INCLUDE (install/adapt now): Removes 20+ AI writing patterns (14.1K★, Python, MIT). Directly plugs into VoxWerx skill and all writing workflows.
- **mizorewww/laya-mlx** — TRIAL (sandbox test): MLX runtime for typed decisions (7K★, Python, Apache-2.0). Test on Apple Silicon for fast local decision models (7-14ms).
- **YaoFANGUK/video-subtitle-remover** — TRIAL (sandbox test): AI video subtitle remover (14K★, Python, Apache-2.0). Test for video workflows; verify AI detection quality.
- **midudev/libros-programacion-gratis** — SKIP: Spanish programming books list (6K★, TypeScript, none). Language-specific, not a tool.
- **nomcopter/react-mosaic** — TRIAL (sandbox test): React tiling window manager (4.8K★, TypeScript, NOASSERTION). Test for dashboard/UI customization in Zo Space.
- **dimensionalOS/dimos** — INCLUDE (install/adapt now): Agentic OS for physical space (4.8K★, Python, Apache-2.0). Core framework for multi-agent robotics; adapt for agent orchestration.
- **igorescobar/jQuery-Mask-Plugin** — SKIP: jQuery form masking (4.7K★, JS, NOASSERTION). Legacy tech, not relevant to modern stack.
- **google-antigravity/antigravity-sdk-python** — TRIAL (sandbox test): Google agent SDK (4.5K★, Python, Apache-2.0). Test as alternative agent framework; verify maturity.
- **agentscope-ai/ReMe** — TRIAL (sandbox test): Agent memory management (3.9K★, Python, Apache-2.0). Test for agent memory in Zo automations.
- **AgnesAI-Labs/agnes-harness** — TRIAL (sandbox test): Agent harness for FDE (4K★, TypeScript, Apache-2.0). Test for forward-deployed engineering workflows.
- **nixzhu/dev-blog** — SKIP: Chinese dev blog repo (3.9K★, none). Not a tool, language-specific content.
- **0xsyr0/OSCP** — SKIP: OSCP cheat sheet (3.9K★, PowerShell, none). Security cert prep, not AI/automation.
- **ui-layouts/uilayouts** — TRIAL (sandbox test): Front-end component library (3.9K★, TypeScript, MIT). Test for Zo Space UI components.
- **andreknieriem/open-headunit** — SKIP: Android Auto head unit (3.7K★, Kotlin, AGPL-3.0). Niche automotive, not relevant.
- **kth-competitive-programming/kactl** — SKIP: C++ competitive templates (3.7K★, C++, none). Not relevant.
- **FB208/OpenBidKit_Yibiao** — TRIAL (sandbox test): AI bid writing tool (3.5K★, JS, AGPL-3.0). Test for proposal generation in publishing pipeline.
- **Armur-Ai/Pentest-Swarm-AI** — TRIAL (sandbox test): AI pentest swarm (3.5K★, Go, AGPL-3.0). Test for security testing in automation pipelines.
- **coddingtonbear/obsidian-local-rest-api** — TRIAL (sandbox test): Obsidian REST API + MCP (3.3K★, TypeScript, MIT). Test for note/vault integration with Zo workspace.
- **Niko1221/Strata** — INCLUDE (install/adapt now): Local AI model runner (58K★, C++, MIT). Perfect for offline Zo automations.
- **microsoft/FreeHand** — TRIAL (sandbox test): Minimal agent harness (9K★, Python, MIT). Test as lightweight alternative to current agent frameworks.
- **mflux-community/mflux** — TRIAL (sandbox test): MLX generative models (2.7K★, Python, MIT). Test for Apple Silicon image generation in pipelines.
- **Exorust/TorchLeet** — TRIAL (sandbox test): PyTorch interview problems (2.7K★, Jupyter, MIT). Educational; test for ML skill building.
- **2ship2harkinian/2ship2harkinian** — SKIP: No description, unclear purpose (2.6K★, C, CC0-1.0).
- **aunetx/blur-my-shell** — SKIP: GNOME Shell blur (2.5K★, JS, GPL-3.0). Desktop customization, not relevant.

- **mozilla-firefox/firefox** — SKIP: Official Firefox browser repo (14K★, JavaScript, NOASSERTION). Not relevant to AI/automation workflows; no integration path for Zo or trading bot.
- **petergyang/no-ai-slop** — INCLUDE (install/adapt now): Removes 20+ AI writing patterns (14.1K★, Python, MIT). Already evaluated in txPhteoDQJU; install in VoxWerx and all writing workflows.
- **mizorewww/laya-mlx** — TRIAL (sandbox test): Native MLX runtime for typed decision models (7.1K★, Python, Apache-2.0). Test for fast local decisions on Apple Silicon; sandbox test with 7-14ms decision latency benchmarks.
- **YaoFANGUK/video-subtitle-remover** — TRIAL (sandbox test): AI subtitle/watermark remover (14K★, Python, Apache-2.0). Already evaluated in Hzx5FVnGq0c; test for local video processing workflows.
- **midudev/libros-programacion-gratis** — SKIP: Spanish programming books list (6.4K★, TypeScript, none). Language-specific educational resource; no technical integration for AI workflows.
- **nomcopter/react-mosaic** — TRIAL (sandbox test): React tiling window manager (4.8K★, TypeScript, NOASSERTION). Test for UI/dashboard layouts; sandbox test for Zo dashboard panels.
- **dimensionalOS/dimos** — INCLUDE (install/adapt now): Agentic OS for physical space (4.8K★, Python, Apache-2.0). Plugs into multi-agent robotics; adapt for agent orchestration with physical I/O.
- **igorescobar/jQuery-Mask-Plugin** — SKIP: jQuery form mask plugin (4.7K★, JavaScript, NOASSERTION). Legacy jQuery library; no relevance to modern Bun/TS/Python stack.
- **google-antigravity/antigravity-sdk-python** — TRIAL (sandbox test): Google AI agent SDK (4.5K★, Python, Apache-2.0). Test for agent loop abstraction; sandbox test with Gemini API.
- **agentscope-ai/ReMe** — TRIAL (sandbox test): Agent memory management kit (3.9K★, Python, Apache-2.0). Test for long-term agent memory; sandbox test with markdown file storage.
- **AgnesAI-Labs/agnes-harness** — TRIAL (sandbox test): Agent harness for forward-deployed engineering (4K★, TypeScript, Apache-2.0). Test for deploy-time agent workflows; sandbox test with real deployment scenarios.
- **nixzhu/dev-blog** — SKIP: Chinese dev blog translations (3.9K★, unknown, none). Language-specific learning resource; no technical integration path.
- **0xsyr0/OSCP** — SKIP: OSCP cheat sheet in PowerShell (3.9K★, PowerShell, none). Security certification prep; not relevant to AI automation workflows.
- **ui-layouts/uilayouts** — TRIAL (sandbox test): Front-end component universe (3.9K★, TypeScript, MIT). Test for UI components; sandbox test for Zo dashboard UI.
- **andreknieriem/open-headunit** — SKIP: Android Auto head unit app (3.7K★, Kotlin, AGPL-3.0). Niche automotive; no relevance to AI/automation.
- **kth-competitive-programming/kactl** — SKIP: C++ competitive programming templates (3.7K★, C++, none). Algorithm reference; not relevant to AI workflows.
- **FB208/OpenBidKit_Yibiao** — TRIAL (sandbox test): AI bid writing tool (3.5K★, JavaScript, AGPL-3.0). Test for proposal generation; sandbox test for Outsource Your Own Brain content pipeline.
- **Armur-Ai/Pentest-Swarm-AI** — TRIAL (sandbox test): AI pentest swarm (3.5K★, Go, AGPL-3.0). Test for security automation; sandbox test on authorized targets only.
- **coddingtonbear/obsidian-local-rest-api** — TRIAL (sandbox test): Obsidian REST API + MCP (3.3K★, TypeScript, MIT). Test for vault integration; sandbox test with Zo workspace knowledge base.
- **Niko1221/Strata** — INCLUDE (install/adapt now): Local AI model runner (58K★, C++, MIT). Already evaluated; install for offline inference.
- **microsoft/FreeHand** — TRIAL (sandbox test): Minimal agent harness (9K★, Python, MIT). Test as alternative to Codex/Claude Code; sandbox test with frontier models.
- **mflux-community/mflux** — TRIAL (sandbox test): MLX generative models on Apple Silicon (2.7K★, Python, MIT). Test for local image generation; sandbox test with diffusion models.
- **Exorust/TorchLeet** — TRIAL (sandbox test): PyTorch interview problems (2.7K★, Jupyter Notebook, MIT). Test for ML interview prep; sandbox test with MCP AI tutor.
- **2ship2harkinian/2ship2harkinian** — SKIP: Zelda game port tooling (2.6K★, C, CC0-1.0). Gaming emulation; no AI/automation relevance.
- **aunetx/blur-my-shell** — SKIP: GNOME Shell blur extension (2.5K★, JavaScript, GPL-3.0). Desktop theming; no relevance to AI workflows.
