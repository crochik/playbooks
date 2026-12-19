---
id: switchboard.4.1
path: switchboard
unit: "4.1"
title: Ask a decision model
level: intermediate
minutes: 8
runs_on: local-cloud-optional
runs_in: app
summary: Some questions want a label and how sure, not a paragraph. Ask one, and read the percentages.
---

## Read
"Is this email spam?" doesn't need an essay. It needs yes or no, and how
sure. Decision models are made for that: you give them an item and a
question with fixed answers, and they return each answer's probability.

In Switchboard these questions live in cases, under Cases in the side
menu.

## Predict
A decision model says "spam: 92%". What does the 92% mean?

- It's 92% of the way through reading
- [x] Over many items it says 92% about, about 9 in 10 really are spam
- The model is 92% accurate on everything

## Try it
Open: settings.models

On the AI providers page, find Decisions. If there's no decision model,
choose The assistant's chat model for now; lesson 4.4 adds a real one.

## Try it
Open: cases.new
Wait for: a case is created

Start from the Spam or not template. Then type one item into the box at
the bottom, such as "You've WON a free cruise, reply with your bank
details", and press Ask.

## Try it
Now try a borderline one, such as "Reminder: your subscription renews
tomorrow". Compare the percentages.

## What happened
### If right
Right. A decision model's percentages are calibrated: they hold on
average over many items, so 92% is right about nine times in ten, and a
borderline item gets a number near the middle.

### If wrong
The percentage is how sure it is, and on a decision model it's
calibrated: over many items, 92% is right about nine times in ten. A
borderline item lands near the middle.

## Check
You set up Decisions with the assistant's chat model. What changes?

- Nothing; any model gives the same numbers
- [x] It works, but slower, and its percentages are guesses
- It refuses to answer

### Why
A chat model writes its numbers like any other text, so they aren't
calibrated, and each answer is a full chat turn. Fine for trying cases;
use a decision model for real work.

## Local vs cloud
Decision models run on your computer for free (lesson 4.4). Hosted ones
are paid per item, usually far less than a chat model, and every item you
ask about goes to the provider.
