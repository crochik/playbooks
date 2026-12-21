---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: learn-ai-beginner
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Learn AI 1: Beginner

The beginner lessons of Learn AI, for curious people and everyday AI users. No code needed.

## Explorer

### What a model is doing
It predicts the next piece of text, one token at a time.

- [1.1 First contact](lessons/explorer-1.1.md)
- [1.2 One word at a time](lessons/explorer-1.2.md)
- [1.3 Dice in the machine](lessons/explorer-1.3.md)
- [1.4 Confident and wrong](lessons/explorer-1.4.md)

### Where AI runs, and what it costs
Built-in, downloaded or cloud: quality, speed, money and privacy.

- [2.1 Built into your device](lessons/explorer-2.1.md)
- [2.3 Into the cloud](lessons/explorer-2.3.md)
- [2.4 Who sees your words](lessons/explorer-2.4.md)

### The conversation is a document
Everything it "remembers" is text the app sends.

- [3.1 It doesn't remember](lessons/explorer-3.1.md)
- [3.2 The hidden first message](lessons/explorer-3.2.md)

### Asking well
Get reliable results on purpose, and measure them.

- [4.1 Say what you mean](lessons/explorer-4.1.md)

### Beyond text
Images and sound in and out, and what runs locally.

- [5.1 Seeing](lessons/explorer-5.1.md)
- [5.3 Hearing you](lessons/explorer-5.3.md)
- [5.4 Speaking back](lessons/explorer-5.4.md)

### Tools and the outside world
The model asks; the app decides.

- [6.1 The model asks, the app acts](lessons/explorer-6.1.md)
- [6.2 You're in charge](lessons/explorer-6.2.md)
