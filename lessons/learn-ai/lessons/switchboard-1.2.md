---
id: switchboard.1.2
path: switchboard
unit: "1.2"
title: Which model is answering?
level: beginner
minutes: 6
runs_on: local-cloud-optional
requires: { tools: none, context: 4K }
summary: Built-in, downloaded and cloud models side by side, and how to tell which one answered.
---

## Read
Switchboard keeps a list of models on the AI providers page. They come in
three kinds:

- **Built-in AI**: the model your device ships with. Nothing to set up.
- **Downloaded model**: a file you download once, that then runs in the app.
- **Cloud models**: OpenAI, Anthropic, Gemini and others, with your own key.

The chip at the top of this lesson shows the model it runs on, and whether
that's on this device or in the cloud.

## Predict
You ask a model on this device and a cloud model the same question. What
differs besides the answer?

- Nothing, a model is a model
- [x] Where your words go, and what it costs
- Only the speed

## Try it
Wait for: a reply
Prompt: How many r's are in "strawberry", and which is heavier, a kilo of feathers or a kilo of iron?

Ask something with a checkable answer, such as: How many r's are in
"strawberry", and which is heavier, a kilo of feathers or a kilo of iron?

## Try it
Wait for: a reply
New chat each time: yes
Prompt: How many r's are in "strawberry", and which is heavier, a kilo of feathers or a kilo of iron?

If you have a second model, switch to it from the chat's ⋯ menu and ask the
same question. If not, read on: the next step shows what this one cost.

## What happened
### If right
Right. A model on this device keeps your words here and costs nothing per
message. A cloud model gets your words on its servers and bills your key
for each one, usually a fraction of a cent.

### If wrong
The answers may differ, but so does what's behind them. A model on this
device keeps your words here and costs nothing per message. A cloud model
gets your words on its servers and bills your key for each one.

## Check
A chat in Switchboard has a model. What happens when you switch it halfway
through a conversation?

- The conversation starts over
- [x] The next reply comes from the new model, with everything said so far
- Both models answer from then on

### Why
Each conversation keeps its own model. Switching sends the whole history to
the new one, which is a quick way to compare models on the same question.

## Local vs cloud
Start on a model that runs here: it's free and private, and fine for most
everyday questions. Add a cloud model on the AI providers page for hard
questions, long documents or pictures, and keep an eye on what it costs.
