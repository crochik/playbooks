# Build with AI 3: Advanced

## How a lesson works

Each lesson follows the same short loop:

1. **Predict.** A question with no wrong answer yet.
2. **Try it.** You run it in a practice chat, and a panel shows the request
   that went out and what came back.
3. **What happened.** The guide explains the result, often with a short
   snippet of the code that would do the same in your app.
4. **Check.** One or two questions to lock it in.

Practice chats are separate from your own. Nothing you do in a lesson
reaches your chats, settings or memory.

## The ideas behind it

- **Measure, don't hope.** A small eval tells you whether a prompt or model change helped. See [An eval for your tools](lessons/developer-4.3.md).
- **Retrieval feeds small models.** Chunk, index and blend keyword and meaning search so a small model gets the right page. See [Chunk and index](lessons/developer-6.2.md).
- **Text it reads can give it orders.** Defend every tool that acts on what the model read. See [Prompt injection defences](lessons/developer-7.2.md).

## Before this book

This book builds on Build with AI 2: Intermediate. It assumes you have seen:

- Pick the model per feature
- Tools are requests your code approves
- Structure beats parsing prose

If one of these is new to you, that book is the quicker way in.

## Where to start

Start with [An eval for your tools](lessons/developer-4.3.md). Units mostly stand on their own, so
skip what you know.

## What you need

Some lessons work on sample files, such as
[Handbook: time off](files/dev/handbook-leave.md). Open them to see what the model will read.

The full list of units and lessons is in [the outline](README.md).
