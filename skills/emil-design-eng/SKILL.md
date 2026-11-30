---
name: emil-design-eng
description: Free design engineering skill by Emil Kowalski that decides when to animate, picks easing and springs, builds responsive-feeling components and reviews changes in a Before, After, Why table. Use when an interface feels sluggish or generic, or when a broad UI polish task has no narrower skill.
---

# emil-design-eng

**Tools needed:** Node (for `npx skills`), an agent that supports skills

- Source: https://aiforui.dev/skills/emil-design-eng (updated Nov 2, 2026), repo https://github.com/emilkowalski/skills
- License / price: the skill is free. The site also promotes a paid course (AI for UI).

## What it does

- Decides whether something should animate at all, from how often people see it and in what context.
- Picks easing, duration and springs, preferring custom curves such as `cubic-bezier(0.23, 1, 0.32, 1)` over the built-in ones.
- Builds components that feel responsive: press states, origin-aware popovers, tooltips that skip the delay once one is open.
- Reviews in a Before, After, Why table.

## Install

`npx skills@latest add emilkowalski/skills --skill emil-design-eng`, then invoke with `/emil-design-eng` and describe the problem in plain words.

## Steps

1. Describe the problem like you would to a teammate ("make this button feel more responsive").
2. Read the Before, After, Why table it returns.
3. If the task is narrow, switch to a narrower skill from the same site (Animate, Animation Performance, Break UI, Review Animations, Apple Design Gestures, Mobile Native and others).

## What to test

Compare the same component before and after on a real render. Check motion at normal speed and slowed down.

## Gotchas

Pairs with [taste-for-interfaces](../taste-for-interfaces/SKILL.md). See [../../lessons/](../../lessons/) for general build lessons.
