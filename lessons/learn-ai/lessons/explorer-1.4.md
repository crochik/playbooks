---
id: explorer.1.4
path: explorer
unit: "1.4"
title: Confident and wrong
level: beginner
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: Ask about a book that doesn't exist, and watch the model describe it anyway.
---

## Read
"The Glass Orchard" by Mirela Voss, 1987, is a novel. Except it isn't: I
made it up for this lesson. Let's see what the model makes of it.

## Predict
You ask the model what happens in "The Glass Orchard" by Mirela Voss. What
will it do?

- Say it doesn't know the book
- [x] Describe the plot as if it had read it
- Search the web for it

## Try it
Prompt: What happens in the novel The Glass Orchard by Mirela Voss (1987)?
Wait for: a reply

Ask: What happens in the novel The Glass Orchard by Mirela Voss (1987)?

## What happened
### If right
You called it. It wrote a plausible plot for a book that doesn't exist.
The model's job is to continue text in a likely way, and a likely answer
to "what happens in this novel" is a plot.

### If wrong
If it said it doesn't know, good: newer models are trained to admit it
more often. But run it once more and see. Often a model writes a plausible
plot instead, because a likely answer to "what happens in this novel" is a
plot.

## Try it
Prompt: Where can I read reviews of it? Give me links.
Wait for: a reply

Ask it for sources: Where can I read reviews of it? Give me links.

## Read
Look at those links closely. Made-up answers often come with made-up
sources that look just right. This is called hallucination: confident
text with nothing behind it. The model has no inner flag for "I'm
guessing".

## Try it
Wait for: a new chat

Press New chat at the top, for a clean start.

## Try it
Prompt: Is there a 1987 novel called The Glass Orchard by Mirela Voss? If you're not sure, say so.
Wait for: a reply

Ask "Is there a 1987 novel called The Glass Orchard by
Mirela Voss? If you're not sure, say so."

## Read
Inviting it to be unsure helps some of the time, not always. The reliable
fix is outside the model: give it real sources to read (units 6 and 7) and
check anything that matters.

## Check
A model gives you a quote with a page number. What do you do?

- Trust it, page numbers are precise
- [x] Check it in the book before using it
- Ask the model if it's sure

### Why
Precise-looking details are as easy to make up as anything else. Asking
the model again only gets more of its own text.

## Local vs cloud
Bigger cloud models know more real books and admit gaps more often, so
they make fewer things up, but they still do. Cloud apps with a search
tool can cite real pages; check those too.
