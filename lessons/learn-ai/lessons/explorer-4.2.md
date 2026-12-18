---
id: explorer.4.2
path: explorer
unit: "4.2"
title: Answers a program can read
level: intermediate
minutes: 9
runs_on: local
requires: { tools: none, context: 4K }
summary: Ask for JSON, the format apps read. See how often a small model keeps to it.
---

## Read
People read answers; programs need them in a fixed shape. The usual shape
is JSON: names and values in braces, like {"name": "Pancakes",
"minutes": 20}. An app can only use the answer if every name and bracket
is exactly where it expects.

## Predict
You ask three times, each in a fresh chat, for a recipe as JSON with
exactly the names "name", "minutes" and "ingredients". How many come back
exactly right?

- All three, every time
- [x] Often all three, but slips happen: extra text, other names, a missing bracket
- None; models can't write JSON

## Try it
Temperature: 1
New chat each time: yes
Wait for: 3 replies
Prompt: Give me a quick breakfast recipe as JSON with exactly these keys: "name" (text), "minutes" (a number), "ingredients" (a list of text). Reply with only the JSON.

Send this three times (each try starts a new chat): Give me a quick
breakfast recipe as JSON with exactly these keys: "name" (text),
"minutes" (a number), "ingredients" (a list of text). Reply with only the
JSON.

## What happened
### If right
Check each reply: words before or after the braces, "minutes" written as
"20 minutes", a key renamed, the list missing? Any of those breaks a
program, even if a person wouldn't mind.

### If wrong
Check each reply: words before or after the braces, "minutes" written as
"20 minutes", a key renamed, the list missing? Even if all three were
right this time, a program needs it right every time.

## Read
Apps don't rely on asking nicely. Most model makers offer structured
output: the app hands over the exact shape, and the model is held to it
while it writes, token by token, so it can't produce anything else. Apps
also check the answer and ask again when it's wrong.

## Check
An app turns receipts into a spending table. What makes it reliable?

- A sterner prompt, in capitals
- [x] Structured output, plus checking each answer before using it
- A higher temperature

### Why
Prompts make good answers likely; structured output and checks make bad
ones impossible or caught. Lower temperature helps a little too.

## Local vs cloud
Big cloud models break JSON less often, and most cloud providers offer
structured output. Some on-device runtimes support it too. Either way,
check before you trust.
