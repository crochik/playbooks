---
id: explorer.2.3
path: explorer
unit: "2.3"
title: Into the cloud
level: beginner
minutes: 8
runs_on: local-cloud-optional
requires: { tools: none, context: 4K }
summary: The same task on this device and in the cloud. What does paying get you?
---

## Read
Cloud models run on big computers at OpenAI, Anthropic, Google and others.
They're hundreds of times bigger than what fits on a phone. You reach them
with your own key, and pay per use.

You don't need one for this lesson; if you have one, you'll compare.

## Predict
On a hard question, what does a cloud model mostly add?

- Speed, but the same quality
- [x] Better answers, especially on hard or long tasks
- Nothing, the device model is the same model

## Try it
Prompt: Plan a 3-day trip to Lisbon for someone who hates crowds, with one rainy-day option per day.
Wait for: a reply

On the lesson's model, ask something that takes real reasoning: Plan a
3-day trip to Lisbon for someone who hates crowds, with one rainy-day
option per day.

## Try it
Wait for: nothing

If you've added a cloud model, switch to it from the chat's ⋯ menu and ask
the same thing. Compare the answers, and how long each took to start.

## Look
Here are the requests this lesson made. If you switched, the last one went
to the cloud model: same words, sent over the internet to the provider.
The Tokens column is what a cloud model bills for, in and out.

## What happened
### If right
Right. A cloud model usually plans better and knows more about places like
Lisbon. For a short or simple question the difference is often small.

### If wrong
A cloud model is a much bigger model, so it usually plans better and knows
more. For a short or simple question the difference is often small, which
is why a local model is a good default.

## Check
Which job is worth sending to a cloud model?

- Fixing the spelling in a text message
- [x] Comparing two long contracts clause by clause
- Turning a list into bullet points

### Why
Long, hard tasks show the gap. Small jobs come out about the same on a
local model, for free and in private.

## Local vs cloud
A trip plan like this costs a fraction of a cent on most cloud models.
What you pay for is quality on hard tasks; what you give up is privacy, as
your words go to the provider (lesson 2.4).
