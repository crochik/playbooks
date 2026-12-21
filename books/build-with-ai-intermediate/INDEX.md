# Build with AI 2: Intermediate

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

- **Pick the model per feature.** The built-in model, a downloaded one and the cloud differ in quality, speed, price and privacy; ship a fallback. See [Pick per feature, with a fallback](lessons/developer-2.4.md).
- **Tools are requests your code approves.** The model asks, your app runs. See [Write a tool](lessons/developer-3.1.md).
- **Structure beats parsing prose.** Ask for a shape your code can read and check it. See [Structured output](lessons/developer-4.1.md).

## Before this book

This book builds on Build with AI 1: Beginner. It assumes you have seen:

- A call is a stream of events, not a string
- You send the whole history every time
- Backends are swappable

If one of these is new to you, that book is the quicker way in.

## Where to start

Start with [What a downloaded model adds](lessons/developer-2.2.md). Units mostly stand on their own, so
skip what you know.

## What you need

Some lessons work on sample files, such as
[Pantry app: weekly team notes](files/dev/meeting-notes.md). Open them to see what the model will read.

The full list of units and lessons is in [the outline](README.md).

When you are done, Build with AI 3: Advanced goes further.
