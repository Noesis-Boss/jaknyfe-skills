# Claude Security — Run This Scan Before You Deploy

- **Channel**: The Next New Thing (Andrew Warner)
- **Published**: 2026-12-01T20:00:26+00:00
- **Video**: https://www.youtube.com/shorts/llbuIUcT_Mw

## Description

Link to the Resource Vault: https://thenextnewthing.ai/Resources
(There is also a clickable link in my bio)

Link to the full video: https://www.youtube.com/watch?v=BrBQRNIDRS8

If you write code, don't skip the security check. Most people build a cool agent or tool and deploy it without checking for vulnerabilities. Claude's official security skill makes that easy: install it, ask Claude to run a security scan on your whole repo at high depth, and it looks for vulnerabilities, ways your app could be exploited, and data that's public when you probably don't want it to be. Depending on the size of your app, a scan can take minutes or hours, but you get back a clear report of what needs fixing. Because Claude wrote the report, it's also very good at acting on it, so you can just say "please fix all of those." There's also an official GitHub Action that runs the same kind of security review on your pull requests.

AI security review helps catch issues, but it doesn't guarantee your code is secure. Keep reviewing critical changes yourself.

#ClaudeSecurity #ClaudeCode #Anthropic #CodeSecurity #AppSecurity #AITools #DevSecOps #GitHub 

🔗 GitHub: https://github.com/anthropics/claude-code-security-review
🔗 Website: https://claude.com/product/claude-security

## Transcript

[transcript unavailable: 
Could not retrieve a transcript for the video https://www.youtube.com/watch?v=llbuIUcT_Mw! This is most likely caused by:

YouTube is blocking requests from your IP. This usually is due to one of the following reasons:
- You have done too many requests and your IP has been blocked by YouTube
- You are doing requests from an IP belonging to a cloud provider (like AWS, Google Cloud Platform, Azure, etc.). Unfortunately, most IPs from cloud providers are blocked by YouTube.

There are two things you can do to work around this:
1. Use proxies to hide your IP address, as explained in the "Working around IP bans" section of the README (https://github.com/jdepoix/youtube-transcript-api?tab=readme-ov-file#working-around-ip-bans-requestblocked-or-ipblocked-exception).
2. (NOT RECOMMENDED) If you authenticate your requests using cookies, you will be able to continue doing requests for a while. However, YouTube will eventually permanently ban the account that you have used to authenticate with! So only do this if you don't mind your account being banned!

If you are sure that the described cause is not responsible for this error and that a transcript should be retrievable, please create an issue at https://github.com/jdepoix/youtube-transcript-api/issues. Please add which version of youtube_transcript_api you are using and provide the information needed to replicate the error. Also make sure that there are no open issues which already describe your problem!]

## Auto-extracted repos

- **anthropics/claude-code-security-review** — 7241★ · Python · pushed 2026-02-11 · license MIT
  - An AI-powered security review GitHub Action using Claude to analyze code changes for security vulnerabilities.
  - https://github.com/anthropics/claude-code-security-review

## Agent eval

### anthropics/claude-code-security-review
- **Functionality**: GitHub Action that uses Claude to perform automated security code reviews on pull requests, identifying vulnerabilities and suggesting fixes.
- **Signals**: 7,241★ · Python · MIT · pushed 2026-02-11 · not archived
- **Recommendation**: INCLUDE — Add to GitHub workflows for all repos (trading bot, Zo automations, publishing pipeline) to catch security issues early; MIT license is permissive.
