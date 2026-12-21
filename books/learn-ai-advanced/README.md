---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: learn-ai-advanced
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Learn AI 3: Advanced

The advanced lessons of Learn AI, for curious people and everyday AI users. No code needed.

## Explorer

### Asking well
Get reliable results on purpose, and measure them.

- [4.4 Measure, don't guess](lessons/explorer-4.4.md)

### Tools and the outside world
The model asks; the app decides.

- [6.4 Too many tools](lessons/explorer-6.4.md)

### Knowledge and agents
Embeddings, retrieval and agents, failure modes included.

- [7.3 Cutting documents](lessons/explorer-7.3.md)
- [7.4 Answer from my documents](lessons/explorer-7.4.md)
- [7.5 Agents](lessons/explorer-7.5.md)
