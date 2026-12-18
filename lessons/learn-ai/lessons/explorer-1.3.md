---
id: explorer.1.3
path: explorer
unit: "1.3"
title: Dice in the machine
level: beginner
minutes: 8
runs_on: local
# No tools, so the device's built-in model can run it too.
requires: { tools: none, context: 4K }
summary: Same question, same answer? Watch a model pick its next word.
---

## Predict
If you ask a model the same thing twice, do you get the same answer?

- Always the same
- Always different
- [x] It depends on a setting

## Studio
Kind: sampler
Prompt: The cat sat on the

A model scores every word that could come next. These are the chances after
"The cat sat on the". Press Pick a word a few times, then move the temperature
and pick again.

- mat: 52%
- floor: 18%
- couch: 12%
- bed: 9%
- roof: 7%
- moon: 2%

## Read
Temperature 0 always takes the top word. Higher temperatures flatten the
chances, so less likely words come up more often.

## Try it
Temperature: 0
New chat each time: yes
Wait for: 2 replies
Prompt: Write a one-line slogan for a bakery

Now with a real model, at temperature 0. Send "Write a one-line slogan for a
bakery", then send it again. Each try starts a new chat, so the model gets
exactly the same words both times.

## Read
Did the two slogans match? At temperature 0 the model takes the top word every
time, so the same words in give the same slogan out. (Earlier steps, above,
keeps both replies.)

## Try it
Temperature: 1.2
New chat each time: yes
Wait for: 2 replies
Prompt: Write a one-line slogan for a bakery

The temperature is now 1.2. Send the same message twice more, again in a new
chat each time.

## Read
Now they differ: at a high temperature less likely words get picked. One more
thing: in the same chat, asking again changes the input (the first slogan is
in it), so even temperature 0 gives a new answer.

## What happened
### If right
You called it. It depends on a setting, the temperature.

### If wrong
It depends on a setting: the temperature. Low is predictable, high is varied.

## Check
You want a model to fill in a form the same way every time. Which temperature?

- [x] 0
- 1
- 2

### Why
Low temperature makes answers repeatable.

## Local vs cloud
Cloud models pick words the same way, and most apps set the temperature for
you. Paying buys better word choices, not less randomness.
