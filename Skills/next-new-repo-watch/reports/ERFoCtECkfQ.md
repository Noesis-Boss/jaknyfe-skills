# SkillEvaluator - GitHub Trending Today

- **Channel**: GitHub Trending Digest (@GitHubTrendingDigest)
- **Published**: 2026-12-05T17:00:24+00:00
- **Video**: https://www.youtube.com/shorts/ERFoCtECkfQ

## Description

SkillEvaluator - https://github.com/NVIDIA/SkillEvaluator

Watch Full Video: https://youtu.be/MUsKsEQMz94/

Wondering if your AI agent's skills are safe and effective? SkillEvaluator with nearly 5,000 stars, is built to answer that. It runs skills and plugins through quality gates, security scans, and semantic overlap detection. Then it compares task results with and without each skill to measure real agent impact. Install it with pip and run checks locally, or use a reusable continuous integration template for automated evaluation on any repository. You won't need to build or maintain test code yourself. It backs these checks with over 500 static rules and patterns. So before you merge a new skill, you can catch issues early and know exactly what changes. Part of the NVIDIA Verified Skills pipeline, and honestly, it makes agent development more trustworthy.

#github #trending #AI #opensource #coding #programming #shorts #youtube #youtubeshorts #githubtrending #githubtrendingdigest

## Transcript

[transcript unavailable: 
Could not retrieve a transcript for the video https://www.youtube.com/watch?v=ERFoCtECkfQ! This is most likely caused by:

YouTube is blocking requests from your IP. This usually is due to one of the following reasons:
- You have done too many requests and your IP has been blocked by YouTube
- You are doing requests from an IP belonging to a cloud provider (like AWS, Google Cloud Platform, Azure, etc.). Unfortunately, most IPs from cloud providers are blocked by YouTube.

There are two things you can do to work around this:
1. Use proxies to hide your IP address, as explained in the "Working around IP bans" section of the README (https://github.com/jdepoix/youtube-transcript-api?tab=readme-ov-file#working-around-IP-bans-requestblocked-or-ipblocked-exception).
2. (NOT RECOMMENDED) If you authenticate your requests using cookies, you will be able to continue doing requests for a while. However, YouTube will eventually permanently ban the account that you used to authenticate with! So only do this if you don't mind your account being banned!

If you are sure that the described cause is not responsible for this error and that a transcript should be retrievable, please create an issue at https://github.com/jdepoix/youtube-transcript-api/issues. Please add which version of youtube_transcript_api you are using and provide the information needed to replicate the error. Also make sure that there are no open issues which already describe your problem!

## Auto-extracted repos

- **NVIDIA/SkillEvaluator** — 4839★ · Python · pushed 2026-12-05 · license Apache-2.0
  - Multi-tier framework for evaluating AI agent skills and plugins with quality gates, security scanning, harness compatibility checks, semantic overlap detection, synthetic evaluation dataset generation, and live agent evaluation that measures how skills affect agent behavior. Ships reusable CI templates that bring every check to any repository.
  - https://github.com/NVIDIA/SkillEvaluator

## Agent eval

**Functionality**: NVIDIA's multi-tier framework for evaluating AI agent skills and plugins. It runs skills through quality gates, security scans, harness compatibility checks, semantic overlap detection, synthetic dataset generation, and live agent evaluation comparing task results with/without each skill. Ships 500+ static rules/patterns and reusable CI templates for automated evaluation on any repo.

**Signals**: 4.8K stars, Python, Apache-2.0 license, actively pushed (2026-12-06). Part of NVIDIA Verified Skills pipeline. Directly addresses skill quality assurance for agent development.

**Recommendation: INCLUDE** — Directly applicable to the Zo Skills ecosystem (100+ skills) and the broader agent development workflow. Can be integrated as a CI gate for skill validation, ensuring skills meet quality/security standards before deployment to Zo automations or the Skills repo. The Python implementation fits the stack, and the reusable CI templates make adoption straightforward. Could run as a pre-deployment check for all skill updates.
