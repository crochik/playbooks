---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: build-with-ai-advanced
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Build with AI 3: Advanced

The advanced lessons of Build with AI, for people building AI into their apps.

## Developer

### Making it reliable
Structured output, context limits and evals.

- [4.3 An eval for your tools](lessons/developer-4.3.md)

### Decisions: answers, not text
System One decision models from code, and when to trust their numbers.

- [5.3 Thresholds and review](lessons/developer-5.3.md)

### Knowledge
Embed, chunk, index and retrieve.

- [6.1 Embeddings on the device](lessons/developer-6.1.md)
- [6.2 Chunk and index](lessons/developer-6.2.md)
- [6.3 Blend keyword and meaning search](lessons/developer-6.3.md)
- [6.4 Feed a small model](lessons/developer-6.4.md)

### Shipping and safety
Sharing models, injection and agents.

- [7.1 One model shared by your apps](lessons/developer-7.1.md)
- [7.2 Prompt injection defences](lessons/developer-7.2.md)
- [7.3 Agents and their limits](lessons/developer-7.3.md)
