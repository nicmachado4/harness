# harness

Notes an agent reads before building. Plain markdown, one file per skill, tool or lesson.

This is the start of a build harness: what to reach for, how to use it, and what to check before showing the result.

## Layout

```
INDEX.md                 generated from skill frontmatter (scripts/build_index.py)
AGENTS.md                the few things an agent cannot discover itself
skills/<name>/SKILL.md   one folder per skill, with frontmatter
tools/<name>.md          libraries and services that are not agent skills
references/              posts, repos and links, one file per source
lessons/                 dated lessons, YYYY-MM-DD-topic.md
memories/                durable facts and preferences, one per file
templates/               skeletons for new entries
scripts/                 build_index.py
```

Start at [INDEX.md](INDEX.md).

## Portable by design

Plain markdown and one small Python script. Nothing depends on a particular agent product. Skill folders follow the common `SKILL.md` convention, so they can be copied into most agent setups. Only the always-loaded file (`AGENTS.md`) is protected: it stays minimal and everything else loads on demand.

## Status

Early. Some entries were read in full, some only from a post and a landing page. Each entry says which. Nothing here was bought or signed up for.

Licensed MIT, see LICENSE.

Related: the Mosaic map of references and ideas, https://nicmachado4.github.io/mosaic/
