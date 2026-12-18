---
id: explorer.4.1
path: explorer
unit: "4.1"
title: Say what you mean
level: beginner
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: A vague ask gets a generic answer. Add details, then examples, and watch the answer sharpen.
---

## Read
The model only knows what's in the chat. When you leave something out, it
fills the gap with the most ordinary guess. Let's write a product blurb
three ways.

## Try it
Wait for: a reply
Prompt: Write a product description for a water bottle.

Send the vague version: Write a product description for a water bottle.

## Predict
What will improve the blurb most?

- Saying "please" and "make it good"
- [x] Saying who it's for, how long, and what's special about it
- Asking the same thing again

## Try it
Wait for: a reply
Prompt: Write a product description for a steel water bottle that keeps drinks cold for 24 hours. It's for hikers. Under 50 words, friendly, no exclamation marks.

Now with details: Write a product description for a steel water bottle
that keeps drinks cold for 24 hours. It's for hikers. Under 50 words,
friendly, no exclamation marks.

## What happened
### If right
Right. Every detail you gave replaced a guess. Audience, length, tone and
the one fact that matters turned a generic blurb into yours.

### If wrong
Politeness and repeats change little. Details do: audience, length, tone
and the one fact that matters each replaced a guess.

## Try it
Wait for: a reply
Prompt: Here are two descriptions in our shop's style. "Trail Mug. Enamel, 350 ml, survives being dropped off a cliff (we checked)." "Camp Spork. Titanium, 18 g, eats soup and steak alike." Write one in the same style for a steel water bottle that keeps drinks cold for 24 hours.

Now show, don't tell. Give two examples of your style: Here are two
descriptions in our shop's style. "Trail Mug. Enamel, 350 ml, survives
being dropped off a cliff (we checked)." "Camp Spork. Titanium, 18 g, eats
soup and steak alike." Write one in the same style for a steel water
bottle that keeps drinks cold for 24 hours.

## Read
Examples carry things that are hard to describe: rhythm, length, a sense
of humor. Models copy patterns well, so two good examples often beat a
paragraph of rules.

## Check
You want the model to write meeting notes the way your team does. What's
the fastest way?

- Describe the format in detail
- [x] Paste one or two past notes as examples
- Ask it to guess your team's style

### Why
An example shows headings, length and tone at once. Add a sentence of
rules only for what the examples don't show.

## Local vs cloud
Clear asks matter even more on small models on the device, which guess
less well. Cloud models fill gaps better, but they still can't know what
you didn't say.
