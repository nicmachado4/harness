# Entry templates

Pick one. Keep a SKILL.md under 500 lines (split detail into sibling files, linked one level deep from SKILL.md; add a table of contents to any file over 100 lines). Only add what the model does not already know.

## Skill: skills/<lowercase-hyphen>/SKILL.md

```
---
name: lowercase-hyphen-name
description: Third person. What it does, then "Use when ..." with trigger words.
---

# Name

**Tools needed:** [tool](../../tools/x.md), plus anything else

- Source:
- License / price:
- Read in full: yes | partly (say what)

## What it does
## Install
## Steps
## What to test
## Gotchas
```

## Lesson: lessons/YYYY-MM-DD-topic.md (one fact per lesson)

```
# Title in the words someone would search while stuck

**Symptom (search words):**
**Decisive fact:** (first, short)
**What failed:**
**Files:**
**Check:** (one command or step that shows the lesson still holds)
```

## Memory: memories/<topic>.md (one fact per file)

```
# Fact in a short searchable title

**Fact:** (first, short)
**Applies when:**
**Source:** (date, where it came from)
```

## Tool: tools/<name>.md

```
# Name
- Kind: tool
- Source / license / price:
## How
## What to test
```

## Reference: references/<name>.md
Source link, date, what was actually read, and a short summary. Do not copy long text.
