---
id: developer.1.3
path: developer
unit: "1.3"
title: Tokens, speed and cost
level: beginner
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: Where the tokens in a call go, what makes a reply slow, and how to show its cost.
---

## Read
Models read and write tokens, pieces of words about four characters long in
English. Every call has input tokens (everything you send) and output tokens
(what it writes back). Cloud providers bill both, and output usually costs
several times more per token.

## Predict
You send "Hi" in a fresh chat, then "Hi" again after a long conversation.
Which call reads more input tokens?

- About the same: it's the same message
- [x] The one after the long conversation
- The first one, because the model has to warm up

## Try it
Wait for: a reply
Prompt: Hi

Send "Hi".

## Try it
Wait for: a reply
Prompt: Explain in about 150 words how a bicycle gear works.

Send "Explain in about 150 words how a bicycle gear works."

## Try it
Wait for: a reply
Prompt: Hi again

Send "Hi again".

## Look
Compare the Tokens column for the first and last requests. Both messages are
two words, but the last request also carries the long explanation, so it
reads several times more. A `~` means the count is estimated from
characters, because this backend doesn't report its own.

## What happened
### If right
Right. Input is everything sent, and the history grows with every turn.

### If wrong
The later call reads far more: input is everything sent, history included,
and the history grows with every turn.

## Read
Two numbers decide how fast a reply feels: time to first token (reading the
input, called prefill) and tokens per second while writing (decode). A long
history slows the first; a long answer, the second. chat_llm keeps them on
every reply, and `ChatView` can show them and the cost:

```dart
ChatView(
  controller: chat,
  showResponseStats: true,   // 2.4 s · first token 420 ms · 91 tok/s · …
  pricing: LlmPricing.listPrices,
);
```

`LlmPricing.none` is the default, so nothing claims a price you didn't set.
`listPrices` is a dated snapshot; `extend` it for your own rates.

## Check
Your summary feature feels slow before the first word appears, but writes
quickly once it starts. What should you shrink first?

- The answer: ask for fewer words
- [x] The input: send less text, or a shorter history
- The temperature

### Why
A slow first token is prefill: the model reading everything you sent. Less
input, or a cached prefix that stays the same between calls, starts the reply
sooner. A slow stream after that is decode speed, which depends on the model
and the hardware.

## Local vs cloud
On this device tokens cost nothing but battery and time, and phones prefill
slowly, so long inputs hurt most here. Cloud models prefill fast but bill
every input token on every turn: at list prices a 2,000-token chat history
re-sent 50 times is 100,000 input tokens: about a cent on the smallest
models, close to a dollar on the largest.
