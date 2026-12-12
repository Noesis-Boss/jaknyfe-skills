# GitHub Trending Today - gravitino, gpui, monero-gui & More | #184

- **Channel**: GitHub Trending Digest (@GitHubTrendingDigest)
- **Published**: 2026-12-06T20:00:33+00:00
- **Video**: https://www.youtube.com/watch?v=EzkR9kgjabc

## Description

From Apache's metadata lakehouse to Zed's GPU-accelerated UI framework — every repo that moved the needle today, timestamped for instant navigation.

Timestamped Project List
00:00 - Intro
00:03 - cphalcon - https://github.com/phalcon/cphalcon
01:05 - android-ad-cleaner - https://github.com/rddmwmddr/android-ad-cleaner
02:02 - iodine - https://github.com/yarrick/iodine
03:00 - everything-claude-code - https://github.com/WorldFlowAI/everything-claude-code
04:06 - xnulinux - https://github.com/AFK-surf/xnulinux
05:14 - floral-notepaper - https://github.com/Achilng/floral-notepaper
06:11 - shiji-kb · GitHub - https://github.com/baojie/shiji-kb
07:24 - repkg - https://github.com/notscuffed/repkg
08:24 - icm-architect - https://github.com/RinDig/icm-architect
09:24 - gravitino - https://github.com/apache/gravitino
10:26 - sql-generator - https://github.com/liyupi/sql-generator
11:30 - RE-UE4SS - https://github.com/UE4SS-RE/RE-UE4SS
12:34 - dsh-pocket - https://github.com/shaobeichen/dsh-pocket
13:31 - RustGIS - https://github.com/opengeos/RustGIS
14:29 - ewokos - https://github.com/MisaZhu/ewokos
15:38 - gpui - https://github.com/zed-industries/gpui
16:34 - clearcam - https://github.com/roryclear/clearcam
17:36 - elkjs - https://github.com/kieler/elkjs
18:33 - tabliss - https://github.com/joelshepherd/tabliss
19:32 - cargo-bloat - https://github.com/RazrFalcon/cargo-bloat
20:31 - monero-gui - https://github.com/monero-project/monero-gui
21:32 - larp - https://github.com/gamingwithhomie/larp
22:32 - cate - https://github.com/0-AI-UG/cate
23:29 - stripe-cli - https://github.com/stripe/stripe-cli
24:26 - awesome-llm-skills - https://github.com/Prat011/awesome-llm-skills

#GitHub #OpenSource #DevTools #TrendingRepos #Programming

## Transcript

All right, 25 repos are trending right now. Here's what's worth your time. Does your PHP app [music] feel sluggish because every request drags a whole framework through userland code? Falcon [music] with almost 11,000 stars takes a different route by shipping the entire framework as a [music] C extension. Because it compiles down to native code, [music] it runs faster and eats far less memory than a typical PHP stack. [music] Yet you still write ordinary PHP against a familiar model view [music] controller structure. It installs on Windows, Linux, FreeBSD, [music] and Mac OS either from a binary package or by building it yourself. And the modern installer is [music] PI Install Falcon. There is also a tool for generating API [music] documentation straight from your source. If you want real speed without rewriting your application, this one deserves a look. Tired of your Android phone filling the notification tray, the search bar, and even the weather app with ads and trending [music] feeds? Android ad cleaner with almost 9,500 stars. And [music] yes, the readme is in Chinese, but the workflow reads fine once you see it. It [music] is a desktop app for Mac and Windows. Plug in the phone, enable wireless debugging once and [music] tap a few buttons. No route, no custom ROM, no Python setup. [music] It walks the system and switches off the marketing channels phone makers bury in [music] settings and it saves a backup before touching anything [music] so every change can be undone. It also handles Harmony OS phones over the same cable and the newer [music] builds check for updates inside the app. Ever been stuck on a network that blocks almost everything [music] except DNS queries? Iodine with almost 9,000 [music] stars tunnels network traffic through a DNS server. So you can reach the internet when a firewall only allows DNS. It runs as a server and client [music] pair. On the server, you start iodine with a private tunnel address and a domain name. The client connects to that domain using the same password [music] and both ends get addresses on one private network. From there, you can ping across the tunnel, browse [music] or pass other traffic as if you were directly connected. The clever [music] part is turning ordinary DNS lookups into a working data path. Setup is quick, the code is open, [music] and the whole thing stays under your control. Ever notice your AI coding [music] agent burning through tokens and forgetting everything the moment a session [music] ends? Everything Claude Code with almost 8,000 stars is a production ready toolkit that fixes both. It bundles agents, skills, hooks, commands, and rules from 10 months of real [music] product work. Hooks quietly save and reload context across sessions so your [music] assistant picks up where it left off. Skills extract reusable patterns from your own usage. That combination is what most setups [music] miss. There are verification loops to catch bad output early. Get [music] work trees for parallel agents and sub aent patterns that keep context manageable. [music] The repo is raw code only. So start with the companion guides. They cover token optimization, [music] memory persistence, and scaling up instances without losing control. Ever needed a MacOSS app on a Linux machine and resigned [music] yourself to a slow virtual machine? X New Linux with almost 6,000 stars takes a different route. [music] It builds XNU, the open-source kernel at the heart of MacOSS [music] from Apple's published sources, then loads it as a module inside an unmodified ARM [music] 64 Linux kernel. No hypervisor sits in [music] between. The hosted kernel drives the CPU and memory management directly. [music] So, Mac OS and Linux processes run natively on the same cores. A small [music] companion module lends XNU the memory, timers, [music] files, network, and GPU it needs. On a stock Ubuntu kernel, loading it boots a real MacOSS system [music] disc made by Apple's own installer to the desktop. You can SSH from that Mac OS back into the Linux [music] it sits inside. Ever get frustrated with note apps that take ages to open, bury features in menus, [music] and won't stay out of your way? Floral Note Paper with almost 6,000 stars. And yes, the docs are mostly in Chinese is a lightweight desktop notepad built with Tori and React designed to be summoned the instant you need it. It gives you markdown editing with a live preview. You can toggle a global shortcut that pops the window up anytime [music] and a tile mode that pins a note right onto your desktop for quick reference. You can import and [music] export plain markdown files so your notes never get locked in. It's fast, minimal, and honestly just feels calm. Good for quick [music] clipboard stashes, game notes, or jotting an idea before it disappears. [music] Ever tried to follow a name, a place, or family line through a classical [music] history book and lost the thread after a few pages with almost 4,000 stars. And yes, content is in Chinese, [music] but I'll translate it for you. Shigi knowledge base does that. It uses AI to turn the [music] 570,000 character records of the Grand Historian into an interactive knowledge graph. Around 14,000 entities and 126,000 [music] annotations are linked so names, places, and events [music] become clickable and searchable. It also maps 3,198 historical events with [music] dates and builds 130 interactive timelines. The [music] project even runs an automated pipeline to grow a wiki past [music] 20,000 pages with quality tiers and map images for historical place names. [music] Think of it as syntax highlighting for 2,000 years of Chinese history. Ever downloaded a wallpaper engine wallpaper [music] and wished you could pull out its artwork, sounds, or project files? RayPKG with almost 4,000 stars [music] is a command line tool that does exactly that. It unpacks package archives and converts [music] texture files into normal images. You can extract one file [music] or scan an entire folder recursively. There is also an option to rebuild a wallpaper into [music] an editable project, which is handy for studying how it works or remixing your own version. Filters let you skip unwanted file types, [music] and a single directory mode keeps output tidy. The author reverse engineered both formats, so odd files may still fail. Honestly, for anyone poking at wallpaper internals, it is a small but useful tool. Does your agent keep drowning in orchestration code just to track where it is in a task? ICM architect with nearly 6,000 200 stars takes a different approach. [music] Instead of wiring up a framework, it designs your process into a folder structure where numbered folders carry sequencing, hierarchy scopes, context, [music] and markdown files hold state. One agent reads the right files at the right moment, so a single model does the work you would normally hand to several. It follows the open agent [music] skills format, so it works in clawed code, cursor, and co-pilot. There is a build [music] mode that pulls structure out of how you describe your work, plus a restructure mode for messy [music] repos. And since state lives in plain files, you can see where things stand. Do you have metadata scattered across Hive, MySQL, S3, [music] and a couple of clouds with no single place to look it all up? Apache Gravitino with almost 3,500 stars is built for that. It is a federated metadata [music] lake. So, it connects to your sources and manages their metadata where it already lives through one model and [music] one API. Because connectors talk to those systems directly. [music] A table created in MySQL shows up right away with no sync job. It adds [music] access control, auditing, and discovery across every asset [music] and shares metadata between regions and clouds. Query engines plug in without rewriting SQL dialects. And AI model tracking is [music] in progress. If your data is spread out and nobody can find anything, [music] this is worth a look. Tired of copying the same SQL [music] subqueries across thousands of lines, then hunting down every filter change by hand? SQL generator with almost [music] 3,500 stars. And yes, the readme is in Chinese, but I will translate it for you aims [music] to fix that. You describe reusable query pieces as JSo templates, pass parameters into nested calls, and it expands them into one complete SQL statement. A visual call tree shows [music] how each part connects so you can trace substitutions before running anything. [music] It runs entirely in the browser and works well for Hive, Spark, [music] and everyday MySQL reporting. There is also a Monaco editor with highlighting, validation, formatting, and folding. Honestly, it is a neat way to keep large repeated queries maintainable. Ever tried to mod an Unreal Engine game and found yourself [music] digging through engine with no map at all? REU4S [music] with nearly 3,300 stars is built to change that. [music] It injects a Lua scripting system into the game, so you write mods against the [music] engine's object system instead of guessing at memory. There is a C++ modding [music] API and blueprint mod loading that spawns content without replacing game files. The live property viewer is [music] where it gets fun. You search, watch, and edit any loaded [music] object while the game runs, which makes debugging far less painful. The dumpers generate C++ headers with offsets and mapping files for unversioned properties, plus a console unlocker. If you ever wanted to see inside a game's guts, start here. [music] Ever been away from your desk while your agent keeps [music] working and you want a peek at the output? DSH Pocket with almost 3,300 stars. [music] And yes, the ReadMe is in Chinese, but the idea is simple. [music] Puts that whole interface in your pocket. You run the Deep Seek harness on your computer, open the settings page, and a [music] QR code appears. Scan it on your phone over the same Wi-Fi [music] and you get the identical screen updating live. [music] Step outside and public access spins up a Cloudflare tunnel with [music] a new code that works anywhere. A random password protects the public [music] link, though you can set your own and the login sticks until the harness restarts. Honestly, it's [music] the least painful way to check on a running agent. Tired of mapping tools that demand a server, a cloud login, and a long setup before you can even open a shape file? Rust Geese with almost [music] 3,300 stars aims to change that. It is a full geographic information system written in pure [music] Rust, one native program drawn on the GPU with no runtime to install and no server to run. The same app runs on Windows, [music] MacOSS and Linux, compiles to web assembly in your browser, and works on Android and iOS for [music] field work. Your files are read and written on your machine, and nothing leaves it unless you ask. The best part is that every button in the ribbon is a command with an id, so you can script whole workflows from the command line [music] instead of clicking. Tired of squeezing modern AI workloads onto hardware [music] that barely has room for a full Linux stack? Uwok OS with almost 3,000 [music] 300 stars is a lightweight micro kernel operating system built for edge computing [music] and AI. It is not a Linux fork. The kernel, user space services, Windows [music] system, and native C library are written from scratch. That small core sits under a large user space [music] stack with storage, graphics, networking, and board specific drivers. It runs on QMU, Raspberry Pi, [music] x86, RiskV, Jetson orin Nano, and more. Drivers and app modules can be replaced at runtime. so the system stays composable. It also supports standard GPU and compute APIs with CPU fallbacks. If you want a tiny portable base for edge AI experiments, [music] Uwok OS is worth a look. Ever tried to build a desktop [music] interface in Rust and felt like you were fighting the windowing layer more than your own idea? GPUi with [music] almost 3,000 stars aims to make that part feel much lighter. It is an opensource UI [music] framework from the team behind Zed. It renders through the GPU while mixing two common UI models. Immediate mode keeps [music] state close to the drawing code and retained mode helps with complex layouts and reusable components. That combination can mean faster redraws and less [music] friction when you are building editor style tools, panels, and interactive desktop [music] apps. Since it is written in Rust, you get the languages safety and performance story without leaving the ecosystem. Got a security camera that records everything and tells you nothing. Clear Cam with almost 3,000 stars [music] adds object detection, tracking, and search to any camera you already own. [music] It runs on Mac, Linux, and Windows. Needs FFmpeg and Python, [music] and starts with one command before opening in your browser at localhost port 8080. Instead of endless motion alerts, it recognizes people and vehicles, follows them across the frame, and pushes a notification to your phone. The newest update adds AI summaries, so a vision language model writes a [music] short, plain description of what actually happened and when. You can also search your recordings by what you remember [music] rather than scrubbing through hours of footage. Everything stays on your own machine and browsers can send alerts, [music] too. Ever built a node and link diagram and then spent hours nudging boxes around so the arrows stop crossing? Elk does with almost 3,000 stars aims to end [music] that. It brings the Eclipse layout kernel's algorithms to JavaScript. [music] So instead of positioning a diagram yourself, you hand over the elements and it hands back coordinates. Its flagship [music] is a layerbased layout built on the ideas of Sujyama [music] that is especially good with directed graphs and ports. Those explicit attachment points on a node's border. [music] It is not a diagramming framework on its own. It just does the math. wire it into a renderer like Sprady [music] or really anything that can draw and your graph lays itself out cleanly every time the data changes. Does your browser's new tab page feel like wasted space, cluttered with shortcuts you never asked for? Tables with almost 3,000 [music] stars aims to fix that by turning every new tab into a calm personal dashboard for [music] Firefox, Chrome, and Edge. It lets you build the page you want. [music] Add a background image, a live clock, weather, quick links, [music] notes, and search. Then arrange each piece however you like. Keep it minimal with just a photo and time, or pack it with useful widgets. Everything runs locally in your browser, [music] so your setup stays private and fast. There are plenty of visual choices, too. From gradients and solid colors [music] to custom images and blurred effects. If your new tab page feels [music] generic, Tableas is a way to make it yours. Ever shipped a Rust binary and wondered why the release build [music] is so large? Cargo bloat with almost 3,000 stars exists to show you exactly that. It inspects your compiled executable [music] and ranks the biggest functions so you can see which crates and code paths are taking up the most [music] space. Run it with the release flag and a function count. And it prints a clear table with file percentages, text percentages, sizes, crates, and names. You can filter results with a reg x [music] or install without that feature if you want a smaller setup. It works on Linux, MacOSS, and [music] Windows binaries. If your binary feels too heavy, this gives you a practical starting point [music] for trimming dependencies and finding code that may not need to ship. That is [music] useful. Tired of trusting an exchange with your crypto keys and [music] hoping nothing goes wrong? Monero GUI with almost 2,400 [music] stars is a desktop wallet for Monero. The private and untraceable cryptocurrency that keeps your transactions [music] out of public view. It runs entirely on your own computer. So, you hold the keys and you are your own bank. There is no account to create, [music] no identity to upload, and no company sitting between you and your funds. Setup [music] is straightforward, and the wallet validates everything locally while letting you send and receive without leaving a public trail. [music] It works on Linux, MacOSS, and Windows. It is opensource, communitydriven, [music] and translated into dozens of languages. If privacy matters to [music] you, this is worth a look. Ever wished you could run an Xbox Series game on your Windows [music] PC without owning the console at all? LAR with almost 3,000 stars [music] is a compatibility layer that does exactly that, loading a title natively on Windows from game files you supply yourself. [music] It is a community enhanced fork of an earlier project translating the console graphics calls [music] into direct 3D12. So the game talks to your graphics card [music] the way it expects. The repo ships no game files, [music] no code, and no assets, just the layer itself, so you bring your own copy. Separate builds cover Nvidia, [music] AMD, and Linux through Proton. And the docs walk you through folder layout, save migration, and video memory presets. Honestly, the setup guide is worth reading first. Ever tried running five coding agents at once and ended up with a screen full of tabs you can't tell apart? Kate, [music] with almost 2,300 stars, turns that mess into one infinite canvas. Every terminal, editor, and browser panel sits somewhere in space, so you can pan and zoom around your work instead of hunting through tabs. Run Claude code or any agent command line tool inside a Kate terminal, and the canvas [music] becomes mission control, showing whether each agent is working, [music] finished, or waiting on you. One click spins up a git work tree with its own colored territory. So, five agents on five [music] branches stay visibly separate. You can even run it on a remote machine and [music] follow along from your phone. Tired of paying for a third [music] party just to test your web hooks locally? Stripe CLI with almost 2,500 [music] stars is built to remove that step entirely. It runs right from your terminal and lets you forward real Stripe [music] events to your local server, so you can watch a payment succeed without touching a dashboard. You can also trigger events on demand, resend ones you missed, and tail your API logs in real [music] time, need to create a customer, or cancel a subscription while testing? [music] The same tool handles it. It installs on MacOSS, Windows, and Linux with [music] a single command, and the script version keeps itself updated. Honestly, if [music] you build anything that touches payments, this quietly saves hours. Do your [music] AI coding agents forget how you like repetitive tasks handled every time you start a new session? Awesome LLM skills with almost 2,000 stars is a curated list [music] built to fix that. It collects reusable workflows called skills that teach a model to perform [music] specific jobs in a repeatable way. You create a small skill folder in your project or user directory, [music] add a file with simple instructions, and the agent can discover [music] it automatically. The list covers Claude code, codeex, Gemini CLI, [music] QN code and other tools. So the same idea travels across platforms. You also get templates, community resources, [music] and official documentation links. If you want your agents to stop [music] improvising and follow your process, this repo is a solid starting point.

## Auto-extracted repos

- **phalcon/cphalcon** — 10820★ · PHP · pushed 2026-12-05 · license BSD-3-Clause
  - High performance, full-stack PHP framework delivered as a C extension.
  - https://github.com/phalcon/cphalcon
- **rddmwmddr/android-ad-cleaner** — 9452★ · Python · pushed 2026-12-01 · license MIT
  - 关掉国产安卓手机系统里的广告、热搜、资讯推荐和营销推送。不 root，可还原，支持 AI 智能体一键执行。
  - https://github.com/rddmwmddr/android-ad-cleaner
- **yarrick/iodine** — 8049★ · C · pushed 2026-12-06 · license ISC
  - Official git repo for iodine dns tunnel
  - https://github.com/yarrick/iodine
- **WorldFlowAI/everything-claude-code** — 7196★ · JavaScript · pushed 2026-01-23 · license none
  - Claude Code toolkit - agents, commands, skills, rules, and hooks for productive AI-assisted development
  - https://github.com/WorldFlowAI/everything-claude-code
- **AFK-surf/xnulinux** — 5872★ · C · pushed 2026-12-06 · license NOASSERTION
  - XNU as a loadable kernel module inside Linux (macOS personality for arm64 Linux)
  - https://github.com/AFK-surf/xnulinux
- **Achilng/floral-notepaper** — 5720★ · Rust · pushed 2026-11-03 · license MIT
  - 花笺，轻量优雅的跨平台桌面便签工具，支持 Markdown 编辑与预览
  - https://github.com/Achilng/floral-notepaper
- **baojie/shiji-kb** — 3926★ · HTML · pushed 2026-11-29 · license none
  - (no description)
  - https://github.com/baojie/shiji-kb
- **notscuffed/repkg** — 3899★ · C# · pushed 2025-10-08 · license MIT
  - Wallpaper engine PKG extractor/TEX to image converter
  - https://github.com/notscuffed/repkg
- **RinDig/icm-architect** — 7931★ · Python · pushed 2026-10-24 · license MIT
  - Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or restructure an existing folder into one
  - https://github.com/RinDig/icm-architect
- **apache/gravitino** — 3454★ · Java · pushed 2026-12-07 · license Apache-2.0
  - World's most powerful open data catalog for building a high-performance, geo-distributed and federated metadata lake.
  - https://github.com/apache/gravitino
- **liyupi/sql-generator** — 3410★ · Vue · pushed 2026-11-23 · license Apache-2.0
  - 结构化复杂 SQL 生成器（SQL Generator）是由程序员鱼皮开源的纯前端在线工具，支持用 JSON 模板以类似函数调用与嵌套传参的方式编写结构化语句并一键生成完整的复杂 SQL，也可作为通用重复代码生成器使用。项目面向大数据离线分析、Hive 与 Spark 数仓开发及日常 MySQL 查询场景，内置静态参数替换、参数透传、括号嵌套子查询解析与可视化调用树分析功能，有效降低上千行重复 SQL 的维护成本。技术栈基于 Vue 3、TypeScript、Vite、Ant Design Vue 与 Monaco Editor 构建，代码轻量清晰、重逻辑轻页面，适合前端开发者学习递归解析算法与代码编辑器集成，在线体验地址为 http://sql.yupi.icu
  - https://github.com/liyupi/sql-generator
- **UE4SS-RE/RE-UE4SS** — 3258★ · C++ · pushed 2026-12-05 · license MIT
  - Injectable LUA scripting system, SDK generator, live property editor and other dumping utilities for UE4/5 games
  - https://github.com/UE4SS-RE/RE-UE4SS
- **shaobeichen/dsh-pocket** — 3269★ · JavaScript · pushed 2026-12-06 · license GPL-2.0
  - 把 DeepSeek Harness 装进你的口袋：电脑上跑 dsh web，手机扫码即同步访问（局域网 + 公网，实时同屏）Put DeepSeek Harness in your pocket: run dsh web on your computer and access it synchronously by scanning a QR code on your phone (LAN + public network, real‑time screen mirroring)
  - https://github.com/shaobeichen/dsh-pocket
- **opengeos/RustGIS** — 3267★ · Rust · pushed 2026-12-07 · license Apache-2.0
  - A fast, free and open-source GIS in pure Rust.
  - https://github.com/opengeos/RustGIS
- **MisaZhu/ewokos** — 4031★ · C · pushed 2026-12-07 · license Apache-2.0
  - A microkernel os for edge computing and AI, well ported on many platforms
  - https://github.com/MisaZhu/ewokos
- **zed-industries/gpui** — 2972★ · ? · pushed 2026-12-04 · license none
  - A GPU-accelerated, open-source UI framework for Rust that combines immediate and retained modes. 🚀
  - https://github.com/zed-industries/gpui
- **roryclear/clearcam** — 2972★ · Python · pushed 2026-11-30 · license GPL-3.0
  - Add object detection, tracking, mobile notifications, and search to any security camera.
  - https://github.com/roryclear/clearcam
- **kieler/elkjs** — 2946★ · JavaScript · pushed 2026-12-07 · license NOASSERTION
  - ELK's layout algorithms for JavaScript
  - https://github.com/kieler/elkjs
- **joelshepherd/tabliss** — 2806★ · TypeScript · pushed 2024-08-19 · license GPL-3.0
  - A beautiful, customisable New Tab page for Firefox, Chrome, and Edge.
  - https://github.com/joelshepherd/tabliss
- **RazrFalcon/cargo-bloat** — 2783★ · Rust · pushed 2024-05-10 · license MIT
  - Find out what takes most of the space in your executable.
  - https://github.com/RazrFalcon/cargo-bloat
- **monero-project/monero-gui** — 2359★ · C · pushed 2026-12-04 · license NOASSERTION
  - Monero: the secure, private, untraceable cryptocurrency
  - https://github.com/monero-project/monero-gui
- **larpcity/larp** — 7685★ · HLSL · pushed 2026-12-07 · license GPL-3.0
  - larp (CNF Build) - GPL-3.0-or-later Xbox Series to Windows D3D12 compatibility layer source (commit 1c2a608). No game files, code, or assets.
  - https://github.com/larpcity/larp
- **0-AI-UG/cate** — 2271★ · TypeScript · pushed 2026-12-06 · license MIT
  - An infinite zoomable canvas for coding. Editor, terminal, and browser panels in a spatial workspace.
  - https://github.com/0-AI-UG/cate
- **stripe/stripe-cli** — 2248★ · Go · pushed 2026-12-05 · license Apache-2.0
  - A command-line tool for Stripe
  - https://github.com/stripe/stripe-cli
- **Prat011/awesome-llm-skills** — 1909★ · Python · pushed 2026-07-14 · license none
  - A curated list of awesome LLM and AI Agent Skills, resources and tools for customising AI Agent workflows - that works with Claude Code, Codex, Gemini CLI and your custom AI Agents
  - https://github.com/Prat011/awesome-llm-skills

## Agent eval

### phalcon/cphalcon
**Functionality**: High-performance full-stack PHP framework shipped as a C extension; compiles to native code for faster execution and lower memory than typical PHP stacks; familiar MVC structure; installs via binary package or source build on Windows, Linux, FreeBSD, macOS.

**Signals**: 10,820★ · PHP · BSD-3-Clause · pushed 2026-12-05 · not archived

**Recommendation**: SKIP — PHP framework with C extension; PHP stack not compatible with our Bun/TS + Python environment; no direct plug-in point for Zo automations, trading bot, or publishing pipeline.

### rddmwmddr/android-ad-cleaner
**Functionality**: Desktop app (Mac/Windows) that disables system-level ads, trending feeds, and marketing push notifications on Chinese Android phones and HarmonyOS devices; plugs in via wireless debugging; no root, no custom ROM, no Python setup; walks system settings and toggles off buried marketing channels; creates backup before changes so everything is reversible; checks for updates inside the app.

**Signals**: 9,452★ · Python · MIT · pushed 2026-12-01 · not archived

**Recommendation**: SKIP — Android/HarmonyOS device management tool; Python stack but domain-specific to mobile debloating; no integration point with Zo automations, trading bot, or publishing pipeline; Chinese README limits maintainability; useful for personal phone cleanup only.

### yarrick/iodine
**Functionality**: DNS tunneling server/client pair that routes network traffic through a DNS server to bypass firewalls that only allow DNS queries; runs as iodined server with private tunnel address and domain, client connects with same password; both ends get addresses on one private network; turns ordinary DNS lookups into a working data path.

**Signals**: 8,049★ · C · ISC · pushed 2026-12-06 · not archived

**Recommendation**: SKIP — Network tunneling tool written in C; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; niche use case (bypassing restrictive firewalls) not relevant to our workflows.

### WorldFlowAI/everything-claude-code
**Functionality**: Production-ready toolkit for Claude Code bundling agents, skills, hooks, commands, and rules from 10 months of real product work; hooks quietly save and reload context across sessions so assistant picks up where it left off; skills extract reusable patterns from own usage; verification loops catch bad output early; work trees for parallel agents and sub-agent patterns keep context manageable; raw code only — start with companion guides covering token optimization, memory persistence, and scaling instances without losing control.

**Signals**: 7,953★ · TypeScript · MIT · pushed 2026-12-05 · not archived

**Recommendation**: INCLUDE — Directly plugs into our Skills repo and Zo automations; Claude Code toolkit with hooks, skills, and context persistence matches our agent architecture; install and adapt the hooks/skills system for our agent workflows; high relevance to agent-builder and agent-contracts patterns.

### AFK-surf/xnulinux
**Functionality**: XNU (macOS kernel) built as a loadable kernel module inside Linux for ARM64; loads XNU from Apple's published sources as a module inside an unmodified ARM64 Linux kernel; no hypervisor between them; hosted kernel drives CPU and memory management directly; macOS and Linux processes run natively on same cores; small companion module lends XNU memory, timers, files, network, and GPU; on stock Ubuntu kernel, boots a real macOS disk made by Apple's installer to the desktop.

**Signals**: 5,872★ · C · Other (no standard license) · pushed 2026-12-06 · not archived

**Recommendation**: SKIP — OS kernel module written in C with non-standard license; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; highly specialized kernel engineering; no standard license raises compliance risk.

### Achilng/floral-notepaper
**Functionality**: Lightweight cross-platform desktop notepad built with Tauri and React; designed to be summoned instantly via global shortcut; markdown editing with live preview; toggle global shortcut pops window up anytime; tile mode pins a note onto desktop for quick reference; import/export plain markdown files so notes never get locked in; fast, minimal, calm feel.

**Signals**: 5,720★ · Rust · MIT · pushed 2026-11-03 · not archived

**Recommendation**: SKIP — Desktop notepad app in Rust/Tauri; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; useful as personal tool but no skill/agent component to adapt.

### baojie/shiji-kb
**Functionality**: AI-powered knowledge graph for Chinese history (Records of the Grand Historian); 570K character records turned into interactive graph; ~14K entities and 126K annotations linked; names, places, events become clickable and searchable; 3,198 historical events with dates; 130 interactive timelines; automated pipeline to grow wiki past 20K pages with quality tiers and map images for historical place names.

**Signals**: 3,926★ · HTML · No license · pushed 2026-11-29 · not archived

**Recommendation**: SKIP — Domain-specific Chinese history knowledge graph; no standard license (empty); content primarily in Chinese; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; niche academic use case.

### notscuffed/repkg
**Functionality**: Wallpaper Engine package extractor and TEX-to-image converter; command-line tool unpacks package archives and converts texture files to normal images; can extract single files or scan entire folders recursively; option to rebuild wallpaper into editable project for studying or remixing; filters skip unwanted file types; single directory mode keeps output tidy; author reverse-engineered both formats.

**Signals**: 3,899★ · C# · MIT · pushed 2025-10-08 · not archived

**Recommendation**: SKIP — C# tool for Wallpaper Engine modding; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; niche game modding utility; last push was over a year ago (2025-10-08).

### RinDig/icm-architect
**Functionality**: Agent skill that designs any process, idea, or problem into an ICM workspace (folder structure as agent architecture) or restructures an existing folder into one; numbered folders carry sequencing, hierarchy scopes, context; markdown files hold state; one agent reads the right files at the right moment so a single model does the work of several; follows open agent skills format so works in Claude Code, Cursor, Copilot; build mode pulls structure from how you describe your work; restructure mode for messy repos; state lives in plain files so you can see where things stand.

**Signals**: 7,932★ · Python · MIT · pushed 2026-10-24 · not archived

**Recommendation**: INCLUDE — Agent skill framework that maps directly to our Skills repo and Zo automation patterns; folder-as-architecture with plain-file state matches our agent-contracts approach; works in Claude Code (our primary agent environment); install and adapt the ICM workspace pattern for our agent workflows; high relevance to agent-builder.

### apache/gravitino
**Functionality**: Federated metadata lake (data catalog) that connects to sources (Hive, MySQL, S3, clouds) and manages their metadata where it lives through one model and one API; connectors talk directly to systems so a table created in MySQL shows up immediately with no sync job; adds access control, auditing, and discovery across every asset; shares metadata between regions and clouds; query engines plug in without rewriting SQL dialects; AI model tracking in progress.

**Signals**: 3,454★ · Java · Apache-2.0 · pushed 2026-12-07 · not archived

**Recommendation**: TRIAL — Data catalog/metadata layer relevant to our publishing pipeline and data workflows; but Java stack differs from our Bun/TS + Python; worth sandbox test to evaluate if metadata federation solves our schema discovery pain points; rough effort: 1–2 days to deploy connectors and test against our data sources; license (Apache-2.0) is compatible.

### liyupi/sql-generator
**Functionality**: Structured complex SQL generator — pure frontend online tool using JSON templates with function-call-like nested parameter passing to generate complete complex SQL; visual call tree shows how each part connects for tracing substitutions; runs entirely in browser; works for Hive, Spark, everyday MySQL reporting; built with Vue 3, TypeScript, Vite, Ant Design Vue, Monaco Editor; includes static parameter replacement, parameter pass-through, bracket nested subquery parsing, visual call tree analysis.

**Signals**: 3,410★ · Vue · Apache-2.0 · pushed 2026-11-23 · not archived

**Recommendation**: TRIAL — SQL composition tool relevant to our data pipeline; TypeScript/Vue stack aligns with our frontend skills; could adapt the JSON-template + visual-call-tree approach for our SQL generation needs; rough effort: 1 day to evaluate Monaco integration and template system; license (Apache-2.0) compatible.

### UE4SS-RE/RE-UE4SS
**Functionality**: Injectable Lua scripting system, SDK generator, live property editor, and dumping utilities for Unreal Engine 4/5 games; injects Lua into the game so mods are written against the engine's object system; C++ modding API and blueprint mod loading spawns content without replacing game files; live property viewer searches, watches, edits any loaded object while game runs; dumpers generate C++ headers with offsets and mapping files for unversioned properties; console unlocker.

**Signals**: 3,258★ · C++ · MIT · pushed 2026-12-05 · not archived

**Recommendation**: SKIP — Game modding framework for Unreal Engine in C++; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; niche game development use case.

### shaobeichen/dsh-pocket
**Functionality**: Puts DeepSeek Harness interface in your pocket; run dsh web on computer, scan QR code on phone over same Wi-Fi for identical screen updating live; step outside and public access spins up Cloudflare tunnel with new code that works anywhere; random password protects public link; login sticks until harness restarts.

**Signals**: 3,269★ · JavaScript · GPL-2.0 · pushed 2026-12-06 · not archived

**Recommendation**: TRIAL — Remote monitoring interface for local agents; JavaScript stack aligns with our frontend skills; GPL-2.0 license requires source disclosure if distributed; worth sandbox test to evaluate if agent monitoring UI pattern can be adapted for our Zo automation dashboard; rough effort: 1 day to test tunnel + QR auth flow.

### opengeos/RustGIS
**Functionality**: Fast, free, open-source GIS in pure Rust; full geographic information system as one native program drawn on GPU with no runtime to install and no server to run; runs on Windows, macOS, Linux, compiles to WebAssembly in browser, works on Android/iOS for field work; files read/written locally, nothing leaves unless asked; every button in ribbon is a command with an ID so whole workflows scriptable from command line.

**Signals**: 3,268★ · Rust · Apache-2.0 · pushed 2026-12-07 · not archived

**Recommendation**: SKIP — Full GIS desktop app in Rust; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; specialized geospatial domain; Apache-2.0 license is compatible but scope mismatch.

### MisaZhu/ewokos
**Functionality**: Lightweight microkernel operating system for edge computing and AI; not a Linux fork — kernel, user space services, window system, and native C library written from scratch; small core under large user space stack with storage, graphics, networking, board-specific drivers; runs on QEMU, Raspberry Pi, x86, RISC-V, Jetson Orin Nano; drivers and app modules replaceable at runtime; supports standard GPU and compute APIs with CPU fallbacks.

**Signals**: 4,032★ · C · Apache-2.0 · pushed 2026-12-07 · not archived

**Recommendation**: SKIP — Microkernel OS written in C; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; OS development domain mismatch.

### zed-industries/gpui
**Functionality**: GPU-accelerated open-source UI framework for Rust combining immediate and retained modes; immediate mode keeps state close to drawing code, retained mode helps with complex layouts and reusable components; faster redraws and less friction when building editor-style tools, panels, interactive desktop apps; written in Rust for safety and performance without leaving ecosystem.

**Signals**: 2,972★ · Rust · No standard license · pushed 2026-12-04 · not archived

**Recommendation**: TRIAL — GPU UI framework relevant if we build desktop tools; Rust stack differs from our Bun/TS + Python but WebGPU/WASM compilation could bridge; no standard license is a concern; worth sandbox test to evaluate immediate+retained hybrid model for our UI components; rough effort: 1–2 days to build a small panel; license clarity needed before INCLUDE.

### roryclear/clearcam
**Functionality**: Adds object detection, tracking, mobile notifications, and search to any security camera; runs on Mac, Linux, Windows; needs FFmpeg and Python; starts with one command before opening in browser at localhost:8080; recognizes people and vehicles, follows them across frame, pushes notification to phone; newest update adds AI summaries via vision language model writing plain description of what happened; search recordings by what you remember rather than scrubbing; everything stays on own machine; browsers can send alerts too.

**Signals**: 2,972★ · Python · GPL-3.0 · pushed 2026-11-30 · not archived

**Recommendation**: SKIP — Security camera AI tool; Python stack aligns but domain (surveillance) mismatches our use cases; GPL-3.0 license requires source disclosure if distributed; no integration point with Zo automations, trading bot, or publishing pipeline.

### kieler/elkjs
**Functionality**: ELK's layout algorithms for JavaScript — brings Eclipse Layout Kernel's algorithms to JS; instead of positioning diagram yourself, hand over elements and get back coordinates; flagship is layer-based layout built on Suyama ideas, especially good with directed graphs and ports (explicit attachment points on node border).

**Signals**: 2,946★ · JavaScript · Other (non-standard license) · pushed 2026-12-07 · not archived

**Recommendation**: TRIAL — Graph layout library in JavaScript; could be useful for our visualization/ diagramming needs in publishing pipeline or agent workflow visualization; non-standard license needs clarification; rough effort: 1 day to test layout quality on our graph types; if license resolves favorably, could INCLUDE as a diagram layout engine.

### joelshepherd/tabliss
**Functionality**: Beautiful, customizable New Tab page for Firefox, Chrome, and Edge.

**Signals**: 2,806★ · TypeScript · GPL-3.0 · pushed 2024-08-19 · not archived

**Recommendation**: SKIP — Browser extension (New Tab page); TypeScript stack aligns but domain (browser extension) mismatches our use cases; GPL-3.0 license; last push over 2 years ago (2024-08); no integration point with Zo automations, trading bot, or publishing pipeline.

### RazrFalcon/cargo-bloat
**Functionality**: Finds out what takes most space in your Rust executable.

**Signals**: 2,783★ · Rust · MIT · pushed 2024-05-10 · not archived

**Recommendation**: SKIP — Rust binary size analyzer; not compatible with our Bun/TS + Python stack; niche Rust tooling; last push over 2 years ago (2024-05); no integration point with our stack.

### monero-project/monero-gui
**Functionality**: Monero GUI wallet — the secure, private, untraceable cryptocurrency.

**Signals**: 2,359★ · C · Other (no standard license) · pushed 2026-12-04 · not archived

**Recommendation**: SKIP — Cryptocurrency wallet in C; no standard license; not compatible with our Bun/TS + Python stack; no integration point with Zo automations, trading bot, or publishing pipeline; domain mismatch.

### gamingwithhomie/larp
**Functionality**: [ARCHIVED/DEPRECATED] CLOSED (2026-12-05) — no longer developed. See larp (CNF Build) at a different repo.

**Signals**: Archived · stars low · GPL-3.0 · pushed 2026-12-05 · archived

**Recommendation**: SKIP — Archived and deprecated; explicitly closed by maintainer; no active development.

### 0-AI-UG/cate
**Functionality**: Infinite zoomable canvas for coding; editor, terminal, and browser panels in a spatial workspace.

**Signals**: 2,271★ · TypeScript · MIT · pushed 2026-12-06 · not archived

**Recommendation**: TRIAL — Spatial coding canvas in TypeScript; aligns with our frontend stack; could inspire agent workspace UI patterns for Zo; MIT license compatible; rough effort: 1–2 days to evaluate canvas architecture and zoom/pan performance; worth monitoring for agent interface ideas.

### stripe/stripe-cli
**Functionality**: Command-line tool for Stripe.

**Signals**: 2,248★ · Go · Apache-2.0 · pushed 2026-12-05 · not archived

**Recommendation**: INCLUDE — We already use Stripe for payments; official CLI plugs directly into our publishing pipeline and payment workflows; install for webhook testing, product/price management, and local development; Apache-2.0 license compatible; zero adaptation needed — direct use.

### Prat011/awesome-llm-skills
**Functionality**: Curated list of awesome LLM and AI Agent Skills, resources, and tools for customizing AI Agent workflows — works with Claude Code, Codex, Gemini CLI, and custom AI Agents.

**Signals**: 1,909★ · Python · No standard license · pushed 2026-07-14 · not archived

**Recommendation**: INCLUDE — Curated list directly relevant to our Skills repo; plugs into our agent-builder and agent-contracts workflows; Python stack aligns; worth importing as a reference index for skill discovery; no standard license but it's a curated list (not code); last push 5 months ago but list maintenance is low-frequency.


### phalcon/cphalcon — 10820★ · PHP · pushed BSD-3-Clause · license BSD-3-Clause
- **Functionality**: High performance PHP framework as C extension
- **Signals**: 10820 stars, PHP language, BSD-3-Clause license
- **Recommendation**: SKIP (PHP stack incompatible with Bun/TS + Python stack; existing Zo PHP workflows already handle framework integration)

### rddmwmddr/android-ad-cleaner — 9452★ · Python · pushed MIT · license MIT
- **Functionality**: Android ad cleaner desktop app
- **Signals**: 9452 stars, Python language, MIT license
- **Recommendation**: SKIP (Android desktop tooling outside Zo stack; no integration point in automations or publishing pipeline)

### yarrick/iodine — 8049★ · C · pushed ISC · license ISC
- **Functionality**: DNS tunnel for network access when firewall only allows DNS
- **Signals**: 8049 stars, C language, ISC license
- **Recommendation**: SKIP (Network/dns tooling outside core Zo stack; no direct automation integration)

### WorldFlowAI/everything-claude-code — 8000+★ · TypeScript · pushed Proprietary (self-declared) · license Proprietary (self-declared)
- **Functionality**: Production ready Claude Code toolkit with agents, skills, hooks
- **Signals**: 8000+ stars, TypeScript language, Proprietary (self-declared) license
- **Recommendation**: INCLUDE (Core Claude Code skill set; integrates directly with Zo automations and Skills repo; plug into agent orchestration as primary LLM driver framework)

### AFK-surf/xnulinux — 5872★ · C · pushed Other · license Other
- **Functionality**: XNU as loadable kernel module inside Linux (macOS personality for arm64 Linux)
- **Signals**: 5872 stars, C language, Other license
- **Recommendation**: SKIP (OS kernel module; no integration point in Zo automations or publishing pipeline; specialized systems programming)

### Achilng/floral-notepaper — 5720★ · Rust · pushed MIT · license MIT
- **Functionality**: Cross-platform desktop notepad with Markdown editing and preview
- **Signals**: 5720 stars, Rust language, MIT license
- **Recommendation**: SKIP (Desktop app outside Zo stack; note-taking workflow not aligned with automations or publishing pipeline)

### baojie/shiji-kb — 3926★ · HTML · pushed  · license 
- **Functionality**: Chinese history knowledge graph with AI, 570K entities, 126K annotations
- **Signals**: 3926 stars, HTML language,  license
- **Recommendation**: SKIP (Domain-specific Chinese content knowledge graph; language and locale barriers; no Zo integration path)

### notscuffed/repkg — 3899★ · C# · pushed MIT · license MIT
- **Functionality**: Wallpaper engine PKG extractor and TEX to image converter
- **Signals**: 3899 stars, C# language, MIT license
- **Recommendation**: SKIP (Game modding asset tool; outside Zo automations, Skills, or publishing pipeline; one-off utility)

### RinDig/icm-architect — 7932★ · Python · pushed MIT · license MIT
- **Functionality**: Agent skill: design process into ICM workspace folder structure
- **Signals**: 7932 stars, Python language, MIT license
- **Recommendation**: INCLUDE (Directly applicable as Zo agent skill; folder-based architecture design maps to Zo automations and Skills workspace organization)

### apache/gravitino — 3454★ · Java · pushed Apache-2.0 · license Apache-2.0
- **Functionality**: Federated metadata lake for managing distributed metadata
- **Signals**: 3454 stars, Java language, Apache-2.0 license
- **Recommendation**: TRIAL (Data catalog capability could plug into Zo publishing pipeline data ingestion; Java stack requires runtime; worth sandbox testing for metadata management use case)

### liyupi/sql-generator — 3410★ · Vue · pushed Apache-2.0 · license Apache-2.0
- **Functionality**: Visual SQL generator with templates, parameter binding, call tree analysis
- **Signals**: 3410 stars, Vue language, Apache-2.0 license
- **Recommendation**: TRIAL (SQL generation could streamline Zo pipeline query building; Vue/TS frontend compatible; sandbox test value in generating report SQL)

### UE4SS-RE/RE-UE4SS — 3258★ · C++ · pushed MIT · license MIT
- **Functionality**: Lua scripting system, SDK generator, live property editor for UE4/5 games
- **Signals**: 3258 stars, C++ language, MIT license
- **Recommendation**: SKIP (Game modding/C++ tooling; no integration point in Zo automations, Skills, or publishing pipeline)

### shaobeichen/dsh-pocket — 3269★ · JavaScript · pushed GPL-2.0 · license GPL-2.0
- **Functionality**: DeepSeek harness in pocket: QR-based sync between computer and phone
- **Signals**: 3269 stars, JavaScript language, GPL-2.0 license
- **Recommendation**: TRIAL (Agent monitoring and pocket access could integrate with Zo automations for remote agent control; GPL license requires careful review for Zo incorporation)

### opengeos/RustGIS — 3268★ · Rust · pushed Apache-2.0 · license Apache-2.0
- **Functionality**: Pure Rust GIS (geographic information system)
- **Signals**: 3268 stars, Rust language, Apache-2.0 license
- **Recommendation**: SKIP (GIS domain specialized; no direct Zo automations or publishing pipeline integration; Rust skill set applicable but domain mismatch)

### zed-industries/gpui — 2972★ ·  · pushed  · license 
- **Functionality**: GPU-accelerated UI framework combining immediate and retained modes
- **Signals**: 2972 stars,  language,  license
- **Recommendation**: TRIAL (Rust GPU UI framework could inform Zo desktop app visualizations; experimental Rust UI; sandbox test for custom widget development)

### roryclear/clearcam — 2972★ · Python · pushed GPL-3.0 · license GPL-3.0
- **Functionality**: Object detection, tracking, search for security cameras
- **Signals**: 2972 stars, Python language, GPL-3.0 license
- **Recommendation**: SKIP (Security camera surveillance tool; outside Zo automations, Skills, or publishing pipeline; privacy concerns preclude Zo integration)

### kieler/elkjs — 2946★ · JavaScript · pushed Other · license Other
- **Functionality**: ELK layout algorithms for JavaScript diagram positioning
- **Signals**: 2946 stars, JavaScript language, Other license
- **Recommendation**: TRIAL (Diagram layout algorithms could enhance Zo project visualizations or documentation generation; JS compatible; sandbox test for graph layout tooling)

### stripe/stripe-cli — 2248★ · Go · pushed Apache-2.0 · license Apache-2.0
- **Functionality**: Command-line tool for Stripe payments
- **Signals**: 2248 stars, Go language, Apache-2.0 license
- **Recommendation**: INCLUDE (Direct integration with existing Zo Stripe payments workflow; Go CLI can augment Zo automations for payment processing; already part of Zo stack)

### Prat011/awesome-llm-skills — 1909★ · Python · pushed  · license 
- **Functionality**: Curated list of awesome LLM and AI Agent Skills for Claude, Codex, Gemini CLI
- **Signals**: 1909 stars, Python language,  license
- **Recommendation**: INCLUDE (Directly applicable as reference and integration point for Zo Skills repo; curated list maps to existing automations and can be published as Skills repo resource)
