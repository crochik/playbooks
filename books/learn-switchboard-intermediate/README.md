---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: learn-switchboard-intermediate
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Get to know Switchboard 2: Intermediate

The intermediate lessons of Get to know Switchboard, for getting the most out of this app.

## Switchboard

### Everyday power
Projects, memory, skills and the palette.

- [2.1 Projects and their instructions](lessons/switchboard-2.1.md)
- [2.2 Memory](lessons/switchboard-2.2.md)
- [2.3 Skills](lessons/switchboard-2.3.md)
- [2.4 The command palette](lessons/switchboard-2.4.md)
- [2.5 See it think](lessons/switchboard-2.5.md)
- [2.6 Make pictures and audio](lessons/switchboard-2.6.md)
- [2.7 Long chats on small models](lessons/switchboard-2.7.md)

### Tools and servers
Give the model hands, and stay in charge.

- [3.1 Connect an MCP server](lessons/switchboard-3.1.md)
- [3.2 Who decides: tool approvals](lessons/switchboard-3.2.md)
- [3.4 Apps inside the chat](lessons/switchboard-3.4.md)

### Decisions
Typed answers with probabilities instead of text.

- [4.1 Ask a decision model](lessons/switchboard-4.1.md)
- [4.2 Build a case](lessons/switchboard-4.2.md)
- [4.3 Run a case over a file](lessons/switchboard-4.3.md)
