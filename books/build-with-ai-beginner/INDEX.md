# Build with AI 1: Beginner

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

- **A call is a stream of events, not a string.** Text arrives in pieces, with tool requests, usage and a reason it stopped. See [One call and its stream of events](lessons/developer-1.1.md).
- **You send the whole history every time.** The model keeps nothing between calls; what you send decides what it knows and what it costs. See [The history you send](lessons/developer-1.2.md).
- **Backends are swappable.** One interface fronts every model, so switching is one line. See [Swap backends in one line](lessons/developer-1.4.md).

## Where to start

Start with [One call and its stream of events](lessons/developer-1.1.md). Units mostly stand on their own, so
skip what you know.

The full list of units and lessons is in [the outline](README.md).

When you are done, Build with AI 2: Intermediate goes further.
