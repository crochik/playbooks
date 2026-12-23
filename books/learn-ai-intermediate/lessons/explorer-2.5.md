---
id: explorer.2.5
path: explorer
unit: "2.5"
title: Free, cheap and paid
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: Cloud models charge per token. Count a chat's tokens and work out what a month of your use would cost.
---

## Read
Cloud models bill by tokens: what you send (input) and what comes back
(output), priced per million. Output costs several times more than input.
Prices change often, so this lesson uses round example numbers: $1 per
million input tokens and $5 per million output tokens, about a mid-priced
model.

## Predict
Each request re-sends the whole chat. In a 20-message chat, which costs the
most?

- Your first message
- [x] Your last message, because it carries all the others
- They all cost the same

## Try it
Prompt: Give me three tips for keeping houseplants alive.
Wait for: 3 replies

Have a short chat: three messages about anything.

## Look
Here is every request. Watch the Tokens column grow: each one carries the
whole chat so far. Add up the column to get the input tokens you'd have
paid for.

## What happened
### If right
Right. Every request carries the whole chat, so late messages cost the
most, and a long chat costs far more than its last message suggests.

### If wrong
The last one costs the most, because every request carries the whole chat
so far. A long chat costs far more than its last message suggests.

## Check
Your three-message chat used about 1,500 input tokens and 600 output
tokens. At $1 and $5 per million, what did it cost?

- About $1.50
- About 15 cents
- [x] About half a cent

### Why
1,500 input tokens is 0.0015 million, so $0.0015. 600 output tokens at $5
per million is $0.003. Together $0.0045, under half a cent.

## Check
You chat 30 times a day, and each chat costs about 2 cents because they run
long. What's a month?

- About 60 cents
- [x] About $18
- About $180

### Why
30 chats × 2 cents = 60 cents a day, × 30 days = $18. That's close to a
subscription, which is how to decide between paying per use and paying
monthly.

## Read
Three ways to pay: free tiers (limited, and your chats may be used to
improve the service), subscriptions (a flat fee for an app like ChatGPT or
Claude, with limits), and API keys like this app uses (pay exactly what
you use, usually not used for training). A model on your device is free
per message.

## Local vs cloud
This lesson cost nothing: it ran on this device. On a cloud model, the
line under each reply shows the tokens, and the cost when the app knows the
price.
Short chats and new chats keep cloud bills small.
