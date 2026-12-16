# SecurityAudit — Cloudflare's AI Security Audit Only Flags Real Risks

- **Channel**: The Next New Thing (Andrew Warner)
- **Published**: 2026-12-14T16:30:22+00:00
- **Video**: https://www.youtube.com/shorts/EoM5UX9KQ_c

## Description

Link to the Resource Vault: https://thenextnewthing.ai/Resources
(There is also a clickable link in my bio)

Link to the full video: https://www.youtube.com/watch?v=pnZh5PAF3VE

SecurityAudit is a free, open-source skill from Cloudflare that lets your coding agent run a multi-phase security audit of your project. What makes it stand out is that it isn't overly verbose. Many security tools bury you in warnings like "this is open to the public," even when it's a public document that's supposed to be public. This one focuses on what actually matters: what the real risk is, and what the impact would be if it were breached, like "someone could access your database and run unlimited searches." Its findings are independently verified and machine-readable, so your agent can act on them. Security is never perfect and always a trade-off, since more security usually means more work and more friction for users, and this skill handles that balance well.

AI security review helps catch issues, but it doesn't guarantee your code is secure. Keep reviewing critical changes yourself.

#SecurityAudit #Cloudflare #AppSecurity #AIAgents #ClaudeCode #CodeSecurity #OpenSource #GitHub 

🔗 GitHub: https://github.com/cloudflare/security-audit-skill

## Transcript

This is from Cloudflare. It's the security audit skill. You've actually I think used this and you liked it because it wasn't too verbose. >> Listen, I really don't want to change everything. I want to know what's actually important. What is the actual risk? And even better, if this was breached, what would the impact be? And a lot of them don't cover that. They just say, oh, this is open to the public. I don't care that it's open to the public. It's a public document. You don't have to tell me that. What's the actual risk? Oh, if this is open, there is some access to your database. You can run unlimited searches. You say, oh, I think I do want to I do want to fix that. So I think this one is a pretty good smart one that kind of takes all that into account. And and security is not a game where you can do it perfectly. And so it makes it hard. It's gray. It's always a tradeoff of a little more security usually means a little bit more work and a little bit more frustration for users, right? So how do you blend that well? I think this one just gets it. >> Download it in the link in the bio.

## Auto-extracted repos

- **cloudflare/security-audit-skill** — 87841★ · JavaScript · pushed 2026-12-15 · license MIT
  - A coding-agent skill for multi-phase security audits with independently verified, machine-readable findings
  - https://github.com/cloudflare/security-audit-skill

## Agent eval

### Repos identified from description / transcript

- **cloudflare/security-audit-skill** — 87841★ · JavaScript · pushed 2026-12-15 · license MIT
  - A coding-agent skill for multi-phase security audits with independently verified, machine-readable findings
  - https://github.com/cloudflare/security-audit-skill

**Recommendation: INCLUDE** — This is a purpose-built security audit skill that plugs directly into Zo automations and Bun/TS stacks. It provides machine-readable findings that your agent can act on. Install/adapt now for any coding agent workflow that needs security validation.

<!-- For each repo: functionality (1-2 sentences), stats, and a recommendation: 
     INCLUDE (install/adapt now) / TRIAL (worth testing) / SKIP (with reason). 
     Tie recommendations to this environment: Bun/TS + Python stack, Zo automations, 
     trading bot, publishing pipeline. -->
