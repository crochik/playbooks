---
id: explorer.3.6
path: explorer
unit: "3.6"
title: Thinking out loud
level: intermediate
minutes: 9
runs_on: local
requires: { tools: none, context: 4K }
summary: A model that writes its working first gets more right. Watch a trick question flip.
---

## Read
In 1.2 you saw a model write one token at a time. Each token it writes
becomes text it can build on. So a model that works a problem through on
the page often gets further than one that answers at once.

## Predict
A trick question, asked two ways: "answer with only the number", and
"think it through step by step, then answer". Which gets it right more?

- Only the number: less room for error
- [x] Step by step
- No difference

## Try it
Prompt: If 5 machines take 5 minutes to make 5 widgets, how long do 100 machines take to make 100 widgets? Answer with only the number of minutes.
Temperature: 0
New chat each time: yes
Wait for: a reply

Ask: If 5 machines take 5 minutes to make 5 widgets, how long do 100
machines take to make 100 widgets? Answer with only the number of minutes.

## Try it
Prompt: If 5 machines take 5 minutes to make 5 widgets, how long do 100 machines take to make 100 widgets? Think it through step by step, then give the number of minutes.
Temperature: 0
New chat each time: yes
Wait for: a reply

Now ask the same question, but end it with: Think it through step by step,
then give the number of minutes.

## What happened
### If right
Right. Writing the steps gives the model more tokens to reason with. The
answer is 5 minutes: each machine makes one widget in 5 minutes.

### If wrong
Step by step usually wins: the steps are extra tokens to reason with, and
each one builds on the last. The answer is 5 minutes: each machine makes
one widget in 5 minutes.

## Read
If both were right, try a harder one, such as: A lily pad patch doubles
every day and covers the lake on day 48. On what day does it cover half?
(Day 47.)

Some models now do this on their own: thinking models (Qwen3, many cloud
models) write hidden working before the answer. In Switchboard it shows
folded above the reply as Thought process.

## Check
Why does "step by step" help?

- It makes the model try harder
- [x] The model reasons with the text it writes, so steps give it more to build on
- It switches to a bigger model

### Why
A model has no hidden scratch paper between tokens. Its working is the
text in the chat, so more working usually means better answers on puzzles
and maths.

## Local vs cloud
Thinking costs time, and on a cloud model you pay for thinking tokens as
output. Use it for puzzles, maths and plans, not for quick replies.
Switchboard lesson 2.5 shows thinking models in the app.
