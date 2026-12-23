---
id: explorer.5.5
path: explorer
unit: "5.5"
title: A real conversation
level: intermediate
minutes: 10
runs_on: local-cloud-optional
requires: { tools: none, context: 4K }
summary: Talk to the model out loud. See the three steps behind it, and why live voice feels so different.
---

## Read
Talk mode chains what you saw in 5.3 and 5.4: hear you, turn it into text,
ask the model, then read the reply aloud. Three steps, each taking a
moment.

## Predict
You start talking while it's answering. What happens in talk mode on the
device?

- It stops and listens straight away, like a person
- [x] It finishes or stops, then has to restart the steps from your words
- It answers both at once

## Try it
Open: talk.start
Wait for: nothing

Start talking and ask a question out loud, something with a short answer.
The first time, your device asks to use the microphone. Notice the pause
between you stopping and it starting: that's the three steps. Press Next
when it has answered.

If this device can't listen, read along.

## Try it
Open: talk.start
Wait for: nothing

Ask for something longer, like a short story. While it's reading aloud,
start talking over it: it doesn't hear you. Press Speak another request and
it stops and listens again. Then press Next.

## What happened
### If right
Right. Each turn waits for the steps in order: listen, transcribe, think,
speak. It can't listen while it speaks, so you had to stop it and start the
chain again.

### If wrong
On the device it's a chain: listen, transcribe, think, speak. It can't
listen while it speaks, so you had to stop it and start the chain again. It
never feels quite like a person.

## Read
Live voice models work differently: one model hears sound and answers in
sound, streaming both ways at once. They can be interrupted mid-word and
hear your tone. The voice modes of the big AI apps work this way.

## Check
Why is live voice faster to answer?

- It uses a faster internet connection
- [x] One model hears and speaks directly, with no text steps in between
- It skips thinking

### Why
Each step in the chain adds a delay. A model that takes sound in and gives
sound out removes two of them.

## Local vs cloud
Talk mode on the device is free and private, with pauses. Live voice is
cloud-only today: natural and quick, priced per minute of audio, and your
voice goes to the provider.
