---
id: switchboard.2.5
path: switchboard
unit: "2.5"
title: See it think
level: intermediate
minutes: 7
runs_on: local-cloud-optional
requires: { tools: none, context: 8K, thinking: true }
summary: Reasoning models think before they answer. Read the thinking, and see what it costs.
---

## Read
Some models work a problem through before they answer. Switchboard shows
that thinking folded above the answer, as Thought process.

## Predict
Does the model's thinking get sent back to it with your next message?

- Yes, it's part of the conversation
- [x] No, it stays in the chat for you to read
- Only on cloud models

## Try it
Wait for: a reply
Prompt: A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. How much is the ball?

Ask a puzzle with a trap, such as: A bat and a ball cost $1.10 together.
The bat costs $1.00 more than the ball. How much is the ball? Then open
Thought process above the answer.

## Look
This shows what the app sent. Find your puzzle and the reply: the thinking
isn't there.

## What happened
### If right
Right. The thinking is kept with the chat for you, but never sent back, so
it doesn't fill the model's window on later turns.

### If wrong
It stays out. The thinking is kept with the chat for you, but never sent
back, so it doesn't fill the model's window on later turns.

## Check
When would you turn thinking down on a connection?

- [x] For quick questions, to get faster and cheaper answers
- For hard math, so it doesn't overthink
- Never; more thinking is always better

### Why
Thinking takes time and, on cloud models, output tokens you pay for. Set it
per connection in the Edit connection dialog: automatic, or a level you
choose.

## Local vs cloud
Qwen3 and other downloaded models think for free on this device, but slowly
on small machines. Cloud reasoning models think faster and better, and bill
the thinking as output.
