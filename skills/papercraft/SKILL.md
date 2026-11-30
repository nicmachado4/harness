---
name: papercraft
description: Builds games, scenes, web pages, animations and films in a pop-up paper style (printed cardstock, hinged folds, tilt-shift lens) with three.js. Use when asked for a paper, pop-up or papercraft look in a game, page, scene or video.
---

# Papercraft


**Tools needed:** [three.js](../../tools/threejs.md)

- Kind: skill
- Source: https://github.com/xikhar/papercraft (MIT). Announced in https://x.com/xikhar/status/2124565795003105494, how-to post https://x.com/dngzsn37461/status/2126607892597903725 (Chinese)
- Uses: three.js
- Read in full: README and the how-to post

## What it does

Builds games, interactive scenes, web pages, animations and videos in one pop-up paper style: printed cardstock pieces with thin cut edges that fold up on hinges from a printed ground, soft shadows tinted by the world, a tilt-shift macro lens, calm paper motion and soft paper sounds. Works for any subject. README examples: a bakery landing page as a storybook, a harbour town that folds up out of the ground, a 20-second paper city film rendered to mp4, a vertical Reel.

## Install

`npx skills add xikhar/papercraft`, or copy `skills/papercraft/` into the agent's skills folder. Then ask for something paper in plain words.

## How

- Try the templates first. Serve `skills/papercraft/assets/` over http, open `/templates/popup-3d/` (three.js) or `/templates/popup-2d/` (Canvas 2D). Walk with WASD or arrows. Replace the example scene.
- In your own project, copy `assets/lib/` and the template harness, then write your own `scene.js`. The bundled code is plumbing only (paper, cards, hinges, light, lens, walking, weather, sound). Design the pieces for the subject. The countryside example is a worked example to read, not parts to assemble.
- Direction comes from references. A photo of a paper model can be the look target. Photos, sketches or a moodboard give the theme, rebuilt in paper. Use an image generator only if asked. Everything can be made in code.
- Formats: 16:9 film, 9:16 Reel, square, 4:5, 4K or a phone page. `capture.py` renders stills and mp4 at standard sizes (`--size reel`, `square`, `4k`).

## What to test

Run `measure.py` for look metrics and `capture.py` with frame checks on real output. Compare frames to the reference before showing anyone. The README describes a measure-and-critique loop.

See also: [match the reference camera](../../lessons/2026-11-28-match-the-reference-camera.md), [check every sign by eye](../../lessons/2026-11-28-check-every-sign-by-eye.md)
