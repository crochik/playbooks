---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: learn-switchboard-advanced
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Get to know Switchboard 3: Advanced

The advanced lessons of Get to know Switchboard, for getting the most out of this app.

## Switchboard

### Tools and servers
Give the model hands, and stay in charge.

- [3.3 Hundreds of tools: search and suggestions](lessons/switchboard-3.3.md)
- [3.5 Sign in to a server](lessons/switchboard-3.5.md)

### Decisions
Typed answers with probabilities instead of text.

- [4.4 Decision models on your computer](lessons/switchboard-4.4.md)

### Under the hood
See and debug what the app does.

- [5.1 Response stats and the network log](lessons/switchboard-5.1.md)
- [5.2 The MCP console and protocol log](lessons/switchboard-5.2.md)
- [5.3 Your own model servers: llama.cpp and MLX](lessons/switchboard-5.3.md)
- [5.4 Big models and your memory](lessons/switchboard-5.4.md)
- [5.5 Share models between apps](lessons/switchboard-5.5.md)
- [5.6 Agents](lessons/switchboard-5.6.md)
- [5.7 Find models on Hugging Face](lessons/switchboard-5.7.md)
