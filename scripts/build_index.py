#!/usr/bin/env python3
"""Generate INDEX.md from the frontmatter of skills/*/SKILL.md. Run from the repo root."""
import pathlib, re
agents = pathlib.Path('AGENTS.md').read_text().count('\n')
assert agents < 40, f'AGENTS.md has {agents} lines, keep it under 40'
rows = []
for p in sorted(pathlib.Path('skills').glob('*/SKILL.md')):
    text = p.read_text()
    m = re.match(r'---\n(.*?)\n---', text, re.S)
    meta = dict(l.split(': ', 1) for l in m.group(1).splitlines() if ': ' in l)
    lines = text.count('\n')
    assert lines < 500, f'{p} has {lines} lines, keep it under 500'
    rows.append(f"| [{meta['name']}]({p.as_posix()}) | {meta['description']} |")
out = '# Index (generated, do not edit)\n\nRun `python3 scripts/build_index.py` after changing a skill description.\n\n| Skill | What it does and when to use it |\n| --- | --- |\n' + '\n'.join(rows) + '\n'
pathlib.Path('INDEX.md').write_text(out)
print(f'{len(rows)} skills indexed')
