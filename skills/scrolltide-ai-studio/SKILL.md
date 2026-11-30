---
name: scrolltide-ai-studio
description: Builds websites where the scroll does one thing: a scroll-played film, layered parallax or a path that draws itself, starting from real shipped builds. Use when asked for a scroll-driven, scrollytelling or parallax site.
---

# Scrolltide AI Studio


**Tools needed:** Playwright and Chromium (for scripts/scrollshot.mjs), Claude Code or Claude.ai skills support

- Kind: skill (free tier)
- Source: https://github.com/scrolltide/ai-studio-skill (created Nov 23, 2026)
- License: skill instructions, patterns and scripts are MIT. The nine bundled builds are for your own and clients' sites, not for redistributing as templates. The larger library (370+ builds) is a paid plan: do not buy it.
- Read in full: README

## What it does

Builds websites where the scroll does one thing: a film played by the scrollbar, layered parallax, or a path that draws itself. It starts from the full source of real shipped builds instead of a description.

## Install

Claude Code: `/plugin marketplace add scrolltide/ai-studio-skill`, then `/plugin install ai-studio@scrolltide`. Or copy `plugins/ai-studio/skills/scrolltide-ai-studio` into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project). Claude.ai: upload the zip under Customize, Skills (code execution must be on).

## Steps

1. Name the page's one scroll moment in a sentence.
2. Pick the closest of the nine free builds.
3. Get that build running first.
4. Make it yours: words, palette, type, media.
5. Check the whole scroll.
6. Hand over the project, the screenshots and what to replace before shipping. It can also write a prompt for Lovable, Bolt, v0, Cursor or Windsurf.

## What to test

Screenshots at 0, 25, 50, 75 and 100 percent of the scroll, on desktop and phone (`scripts/scrollshot.mjs`, needs Playwright and Chromium). It flags a pinned stage that stops moving between checkpoints, so a broken scroll scene cannot pass on a good first screen. Also check errors, sideways scroll, fonts, video and hotlinked assets.

## Gotchas

See the "What to test" section and the notes in [../../lessons/](../../lessons/).
