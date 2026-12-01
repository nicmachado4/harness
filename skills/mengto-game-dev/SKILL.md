---
name: mengto-game-dev
description: Lists Meng To's three MIT game-development skills (placeable 3D structures, a glass game HUD, 3D construction animation) from his open-source Skills repo. Use when building a 3D browser game, a HUD over moving 3D gameplay, or build and upgrade animations.
---

# Meng To's game-development skills


- Kind: skills (three), MIT
- Source: https://x.com/MengTo/status/2127674297443623209 (Meng To, Dec 1, 2026)
- Repo: https://github.com/MengTo/Skills (MIT), under agent-skills/game-development/

From his post: he built a cozy village builder where you hunt, farm, manage resources and build a castle, in 3 days, in code with Astra 6.2, Tripo 3D for characters, ElevenLabs for music and an Earshot skill for sound effects, and open-sourced the skills. That build account is his own, not verified here. The repo describes itself as agent skills for designers and builders using Codex, Claude, Cursor and other AI coding agents.

| Skill | What it covers |
| --- | --- |
| site-3d-game-structures, [link](https://github.com/MengTo/Skills/tree/main/agent-skills/game-development/site-3d-game-structures) | Placeable houses, castles, walls and bridges: a modular building kit, terrain fitting on slopes, upgrades, and keeping a structure's visual footprint matched to its walkable space. |
| design-glass-game-hud, [link](https://github.com/MengTo/Skills/tree/main/agent-skills/game-development/design-glass-game-hud) | Translucent toolbars, anchored inspectors and upgrade menus over moving 3D gameplay, keeping labels, focus and the action underneath readable. |
| animate-3d-construction, [link](https://github.com/MengTo/Skills/tree/main/agent-skills/game-development/animate-3d-construction) | Construction sequences, scaffolding and staged mesh reveals that finish in the exact playable model state, driven by one reversible build clock. |

## Install

Copy the skill's folder from the repo into the agent's skills folder. Each is a standalone SKILL.md with its own license field (MIT).

## Note

The three skills share one game but work independently: structures for what gets placed, the HUD for how it is controlled, construction animation for how it appears. Test on real gameplay backgrounds, not menu mockups.
