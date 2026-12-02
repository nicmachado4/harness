---
name: blender-mcp-gemini-neon-antigravity
description: Workflow for letting an AI agent build 3D scenes in Blender through MCP, using Google Antigravity and the Gemini 4 Neon model. Use when generating 3D assets, renders or scenes by prompting an agent that drives Blender.
---

# Blender MCP + Gemini 4 Neon + Google Antigravity

- Kind: tool combination (agent + model + Blender bridge)
- Source: https://x.com/soumyadesign/status/2127689203198943595 (Soumya, Design @Google, Dec 1, 2026): "WIP with Neon, Antigravity and Blender MCP", with a short video. The post gives no setup steps or prompts; the details below come from the official pages.

## The three pieces

| Piece | What it is | Link |
| --- | --- | --- |
| Blender MCP (now "mcp-for-blender") | Community plugin that lets any LLM control Blender 3D through the Model Context Protocol: prompt-assisted modeling, scene creation and manipulation. Third-party, not made by the Blender Foundation. The package was renamed from blender-mcp; existing setups keep working. GPL v3. | https://github.com/ahujasid/mcp-for-blender , https://www.mcp-for-blender.com/ |
| Google Antigravity | Google's agentic development platform (launched Nov 18, 2025): a desktop command center for running multiple agents in parallel, plus an IDE, terminal and SDK. Agents can run in the background or alongside you. | https://antigravity.google/docs/overview/ |
| Gemini 4 Neon | Google model released Nov 18, 2026, built for long, tool-heavy agent work. 1M-token context. API price $3 per million input tokens and $15 per million output tokens. In Antigravity it is available to paid Google AI Pro and Ultra subscribers. | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ |

## How they fit

Antigravity runs the agent, Neon is the model behind it, and Blender MCP is the tool the agent calls to act inside Blender. Google's launch post shows the pattern: Neon driving Blender MCP in Antigravity with its /swarm feature to build a photorealistic 3D lab bench. Google describes Neon as able to direct parallel Gemini 4 Hydrogen subagents.

## Use

1. Install Blender and the mcp-for-blender add-on, following its README.
2. Add the Blender MCP server to Antigravity's MCP settings.
3. Pick Gemini 4 Neon as the model and prompt a scene in plain language.
4. Have the agent look at its own renders and iterate, rather than trusting the first pass.

## Notes

- The MCP server can run arbitrary Python inside Blender, so use it on a scratch project and save your files first.
- Neon access in Antigravity needs a paid Google AI plan.
- Steps 1 to 3 are the general setup, not taken from the post. Check the current README and Antigravity MCP docs when you set it up.
