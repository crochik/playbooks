---
# A lesson pack. See FORMAT.md at the repository root.
format: 1
id: learn-ai
author: Switchboard
model:
  # Most lessons will call tools and need room for their results. A lesson
  # that needs less says so in its own front matter (`requires:`).
  requires: { tools: basic, context: 16K }
  # Best first, by name in the app's model list.
  suggest: [Gemma 4 E2B, Gemma 4 E4B, Qwen3 4B]
  cloud: optional
---

# Learn AI by trying it

Short experiments with a guide beside you. Lessons start on a free model on
this device when there is one; cloud models are optional and say what they
cost.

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
- [2.2 Download a brain](lessons/explorer-2.2.md)
- [2.3 Into the cloud](lessons/explorer-2.3.md)
- [2.4 Who sees your words](lessons/explorer-2.4.md)
- [2.5 Free, cheap and paid](lessons/explorer-2.5.md)
- [2.6 Pick the right one](lessons/explorer-2.6.md)

### The conversation is a document
Everything it "remembers" is text the app sends.

- [3.1 It doesn't remember](lessons/explorer-3.1.md)
- [3.2 The hidden first message](lessons/explorer-3.2.md)
- [3.3 The window](lessons/explorer-3.3.md)
- [3.4 Forgetting on purpose](lessons/explorer-3.4.md)
- [3.5 Memory that lasts](lessons/explorer-3.5.md)
- [3.6 Thinking out loud](lessons/explorer-3.6.md)

### Asking well
Get reliable results on purpose, and measure them.

- [4.1 Say what you mean](lessons/explorer-4.1.md)
- [4.2 Answers a program can read](lessons/explorer-4.2.md)
- [4.3 Know-how in a folder](lessons/explorer-4.3.md)
- [4.4 Measure, don't guess](lessons/explorer-4.4.md)

### Beyond text
Images and sound in and out, and what runs locally.

- [5.1 Seeing](lessons/explorer-5.1.md)
- [5.2 Making pictures](lessons/explorer-5.2.md)
- [5.3 Hearing you](lessons/explorer-5.3.md)
- [5.4 Speaking back](lessons/explorer-5.4.md)
- [5.5 A real conversation](lessons/explorer-5.5.md)

### Tools and the outside world
The model asks; the app decides.

- [6.1 The model asks, the app acts](lessons/explorer-6.1.md)
- [6.2 You're in charge](lessons/explorer-6.2.md)
- [6.3 Plug in a server](lessons/explorer-6.3.md)
- [6.4 Too many tools](lessons/explorer-6.4.md)
- [6.5 Text that gives orders](lessons/explorer-6.5.md)

### Knowledge and agents
Embeddings, retrieval and agents, failure modes included.

- [7.1 Meaning as numbers](lessons/explorer-7.1.md)
- [7.2 Search by meaning](lessons/explorer-7.2.md)
- [7.3 Cutting documents](lessons/explorer-7.3.md)
- [7.4 Answer from my documents](lessons/explorer-7.4.md)
- [7.5 Agents](lessons/explorer-7.5.md)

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
- [4.3 An eval for your tools](lessons/developer-4.3.md)

### Decisions: answers, not text
System One decision models from code, and when to trust their numbers.

- [5.1 A label from a chat model](lessons/developer-5.1.md)
- [5.2 Ask a decision model](lessons/developer-5.2.md)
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

## Switchboard
How to use AI Switchboard, and why each part is there.

### Getting started
Models, chats, files and voice.

- [1.1 Your first chat](lessons/switchboard-1.1.md)
- [1.2 Which model is answering?](lessons/switchboard-1.2.md)
- [1.3 Download a model that fits](lessons/switchboard-1.3.md)
- [1.4 Add a cloud model with your key](lessons/switchboard-1.4.md)
- [1.5 Attach a photo or file](lessons/switchboard-1.5.md)
- [1.6 Dictate, listen and talk](lessons/switchboard-1.6.md)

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
- [3.3 Hundreds of tools: search and suggestions](lessons/switchboard-3.3.md)
- [3.4 Apps inside the chat](lessons/switchboard-3.4.md)
- [3.5 Sign in to a server](lessons/switchboard-3.5.md)

### Decisions
Typed answers with probabilities instead of text.

- [4.1 Ask a decision model](lessons/switchboard-4.1.md)
- [4.2 Build a case](lessons/switchboard-4.2.md)
- [4.3 Run a case over a file](lessons/switchboard-4.3.md)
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
