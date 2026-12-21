---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
# Progress kept for these lessons in the earlier single book carries over.
moved_from: learn-ai
id: learn-switchboard-beginner
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Get to know Switchboard 1: Beginner

The beginner lessons of Get to know Switchboard, for getting the most out of this app.

## Switchboard

### Getting started
Models, chats, files and voice.

- [1.1 Your first chat](lessons/switchboard-1.1.md)
- [1.2 Which model is answering?](lessons/switchboard-1.2.md)
- [1.3 Download a model that fits](lessons/switchboard-1.3.md)
- [1.4 Add a cloud model with your key](lessons/switchboard-1.4.md)
- [1.5 Attach a photo or file](lessons/switchboard-1.5.md)
- [1.6 Dictate, listen and talk](lessons/switchboard-1.6.md)
