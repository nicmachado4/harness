# Agent notes

Always loaded, so keep it short (under 40 lines). Add a line only if an agent cannot find it by reading the repo. Everything else goes in a skill, lesson, memory or tool file.

- Before building, read INDEX.md, open the matching `skills/<name>/SKILL.md`, and grep `lessons/` for the symptom words.
- Test on real rendered output, compare with the reference, and say what falls short.
- Never buy or sign up for anything an entry marks as paid.
- Add entries from `templates/`. Naming: skills `skills/<lowercase-hyphen>/SKILL.md`, lessons `lessons/YYYY-MM-DD-topic.md`, one fact per lesson. Fix a wrong lesson in place.
- After editing a skill description, run `python3 scripts/build_index.py`.
- Durable preferences and facts live in `memories/`. Read or grep them when the task touches the topic.
