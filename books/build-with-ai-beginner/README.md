---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: build-with-ai-beginner
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Build with AI 1: Beginner

The beginner lessons of Build with AI, for people building AI into their apps.

## Developer

### A model from code
One call, its events, and what it costs.

- [1.1 One call and its stream of events](lessons/developer-1.1.md)
- [1.2 The history you send](lessons/developer-1.2.md)
- [1.3 Tokens, speed and cost](lessons/developer-1.3.md)
- [1.4 Swap backends in one line](lessons/developer-1.4.md)

### Built-in, downloaded or cloud
What each kind of model can handle, and what to ship to your users.

- [2.1 What the built-in model can handle](lessons/developer-2.1.md)
