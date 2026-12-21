---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: build-with-ai-intermediate
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Build with AI 2: Intermediate

The intermediate lessons of Build with AI, for people building AI into their apps.

## Developer

### Built-in, downloaded or cloud
What each kind of model can handle, and what to ship to your users.

- [2.2 What a downloaded model adds](lessons/developer-2.2.md)
- [2.3 When the cloud earns it](lessons/developer-2.3.md)
- [2.4 Pick per feature, with a fallback](lessons/developer-2.4.md)

### Giving it hands
Tools, approvals and MCP.

- [3.1 Write a tool](lessons/developer-3.1.md)
- [3.2 Approvals and hints](lessons/developer-3.2.md)
- [3.3 Your app's screens as tools](lessons/developer-3.3.md)
- [3.4 Connect and build an MCP server](lessons/developer-3.4.md)

### Making it reliable
Structured output, context limits and evals.

- [4.1 Structured output](lessons/developer-4.1.md)
- [4.2 Context limits and policies](lessons/developer-4.2.md)

### Decisions: answers, not text
System One decision models from code, and when to trust their numbers.

- [5.1 A label from a chat model](lessons/developer-5.1.md)
- [5.2 Ask a decision model](lessons/developer-5.2.md)
