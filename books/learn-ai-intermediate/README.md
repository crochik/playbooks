---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: learn-ai-intermediate
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Learn AI 2: Intermediate

The intermediate lessons of Learn AI, for curious people and everyday AI users. No code needed.

## Explorer

### Where AI runs, and what it costs
Built-in, downloaded or cloud: quality, speed, money and privacy.

- [2.2 Download a brain](lessons/explorer-2.2.md)
- [2.5 Free, cheap and paid](lessons/explorer-2.5.md)
- [2.6 Pick the right one](lessons/explorer-2.6.md)

### The conversation is a document
Everything it "remembers" is text the app sends.

- [3.3 The window](lessons/explorer-3.3.md)
- [3.4 Forgetting on purpose](lessons/explorer-3.4.md)
- [3.5 Memory that lasts](lessons/explorer-3.5.md)
- [3.6 Thinking out loud](lessons/explorer-3.6.md)

### Asking well
Get reliable results on purpose, and measure them.

- [4.2 Answers a program can read](lessons/explorer-4.2.md)
- [4.3 Know-how in a folder](lessons/explorer-4.3.md)

### Beyond text
Images and sound in and out, and what runs locally.

- [5.2 Making pictures](lessons/explorer-5.2.md)
- [5.5 A real conversation](lessons/explorer-5.5.md)

### Tools and the outside world
The model asks; the app decides.

- [6.3 Plug in a server](lessons/explorer-6.3.md)
- [6.5 Text that gives orders](lessons/explorer-6.5.md)

### Knowledge and agents
Embeddings, retrieval and agents, failure modes included.

- [7.1 Meaning as numbers](lessons/explorer-7.1.md)
- [7.2 Search by meaning](lessons/explorer-7.2.md)
