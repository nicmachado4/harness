---
name: taste-for-interfaces
description: Lists five agent skills that keep AI-built interfaces from looking generic (Uizze, ThinkUI, UI UX Pro Max, Vercel agent skills, Taste Skill) and how to test them. Use when an agent-made interface looks generic and needs taste, references or a design check.
---

# Taste for interfaces: skills that stop generic AI design


**Tools needed:** Node 22+ and Chrome for the Taste Skill checker; Claude Code plugin support

- Kind: skills (five)
- Source: https://x.com/dionisselamii/status/2127059546866651498 (Nov 29, 2026). The poster says the first does most of the work. That is his opinion, not verified here.
- Read in full: the five landing pages and READMEs, partly (see each)

| # | Skill | Notes |
| --- | --- | --- |
| 1 | Uizze, http://uizze.com | UI taste for AI agents. Its page only says "Show AI what good looks like". How it works is unknown. Check before relying on it. |
| 2 | ThinkUI, http://thinkui.xyz | Gives Claude Code, Cursor and other MCP clients real screens from live products, with the source attached. **Paid**: 12 free calls, 3-day trial, then $7.99 a month (lifetime $152). Not signed up for. |
| 3 | UI UX Pro Max, https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | MIT. Design intelligence for UI and UX across platforms. Claude Code: `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`. |
| 4 | Vercel agent skills, https://github.com/vercel-labs/agent-skills | Vercel's collection, including React and Next.js performance rules (40+, ranked by impact). More about speed and code quality than looks. |
| 5 | Taste Skill, https://github.com/Leonxlnx/taste-skill | MIT, homepage tasteskill.dev. Art direction, reference images and a real-browser check. Claude Code: `/plugin marketplace add Leonxlnx/taste-skill`, then `/plugin install taste-skill@taste-skill`. Its checker renders at 1440, 1024, 820, 768 and 390 wide and prints PASS, WARN or FAIL. |

## What to test

Build the same page twice, with and without the skill, and compare frames side by side. Judge from real renders at desktop and phone width.

## Note

Skills like these are aids. The project's own taste bar (personal, crafted, a point of view) comes first.

## Gotchas

See the "What to test" section and the notes in [../../lessons/](../../lessons/).
