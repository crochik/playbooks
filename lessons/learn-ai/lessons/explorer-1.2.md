---
id: explorer.1.2
path: explorer
unit: "1.2"
title: One word at a time
level: beginner
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: A model writes one token at a time, and never sees letters. Catch it out.
---

## Read
A model doesn't plan a whole answer and then type it. It picks one piece of
text, adds it to what's there, and picks again, until it picks "stop". The
pieces are called tokens: whole short words, or chunks of longer ones.

## Studio
Kind: sampler
Prompt: The capital of France is

Here is what a model scores after "The capital of France is". Pick a word
a few times: the next step would score again from scratch, with that word
added.

- Paris: 88%
- a: 4%
- located: 3%
- the: 3%
- not: 1%
- Lyon: 1%

## Predict
Models read tokens, not letters. Ask one how many times the letter r
appears in "strawberry". What do you expect?

- [x] It may well get it wrong
- It gets it right; counting is easy
- It refuses to answer

## Try it
Prompt: How many times does the letter r appear in the word strawberry? Answer with just the number.
Temperature: 0
Wait for: a reply

Ask: How many times does the letter r appear in the word strawberry?
Answer with just the number.

## What happened
### If right
You saw it coming. "strawberry" reaches the model as one or two tokens,
not ten letters, so it has to recall the spelling instead of reading it.
(There are 3.)

### If wrong
Even if it got 3 this time, it was recalling, not reading: "strawberry"
reaches the model as one or two tokens, not ten letters. Small models
miss this often.

## Try it
Prompt: Spell strawberry one letter per line, numbering each r, then say how many r's there are.
Temperature: 0
Wait for: a reply

Now make it write the letters out first: Spell strawberry one letter per
line, numbering each r, then say how many r's there are.

## Read
Writing the letters out turns them into separate tokens the model can
"see" in the chat, so the count usually comes out right. Giving a model
room to write its working is a trick you'll meet again in 3.6.

## Look
This is what the app sent. Each request carries the whole chat; the Tokens
column counts pieces, not words. A short English word is often one token,
a long or rare one several.

## Check
Why do models stumble on letter puzzles?

- They're bad at counting
- [x] They see text as tokens, not letters
- The app hides the letters

### Why
The app turns your text into tokens before the model sees it. Letters
inside a token are invisible unless the model remembers them.

## Local vs cloud
Cloud models use tokens too, and you pay per token, in and out. Bigger
models remember more spellings, so they slip less, but the same trick
catches them now and then.
