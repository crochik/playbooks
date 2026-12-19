---
id: explorer.7.2
path: explorer
unit: "7.2"
title: Search by meaning
level: intermediate
minutes: 10
runs_on: local
summary: Give the model a search that matches words, not meaning. Watch "car" find the carpet and miss the sedan.
layout: notebook
tools: [documents]
documents: [files/notes-vehicle.md, files/notes-living-room.md, files/notes-bicycle.md, files/notes-garden.md]
setup:
  instructions: >-
    You are the user's assistant. Answer questions about their notes by
    calling search_documents and read_document. Use only what the notes
    say.
---

## Read
Four of your notes sit at the top: the car, the living room, the bike and
the garden. The model's search tool in this lesson matches words, the way
simple search boxes do: a note matches if it contains the word.

Open the notes and check: the car note never says "car".

## Predict
You ask what you need to do for your car. The model searches for "car".
What comes back?

- [x] The living room note, because "carpet" contains "car"
- The vehicle note, because a sedan is a car
- Every note

## Try it
Wait for: a reply
Prompt: Search my notes: what do I need to do for my car?

Run Prompt 1, then tap the tool line to see what the search returned.

## What happened
### If right
Right. "carpet" contains "car", and nothing in the vehicle note does, so
word matching found the wrong note and missed the right one. A model that
reads closely may notice and search again for "vehicle" or "tires".

### If wrong
Word matching knows letters, not meaning: "carpet" contains "car", and the
vehicle note never says it. A model that reads closely may notice and
search again with other words, but it can only find what the words find.

## Try it
Wait for: a reply
Prompt: How do I stop my bike being stolen? Check my notes.

Run Prompt 2. The bike note says "bicycle", "U-lock" and "frame", but not
"bike" or "stolen".

## Read
Did it find the bicycle note? Only if it tried other words. Search by
meaning (7.1) would place "stop my bike being stolen" right next to the
U-lock note, and "car" next to the sedan, not the carpet.

## Check
Your notes app finds "invoice" when you type "invoice", but not when you
type "bill I need to pay". What would fix that?

- Typing slower
- [x] Search by meaning, alongside the word search
- Renaming every note

### Why
Word search is exact and fast; meaning search catches different words for
the same thing. Good search uses both and merges the results.

## Local vs cloud
Both kinds of search can run on the device. Switchboard uses meaning, with
an on-device embedding model, to suggest tools. Cloud search services do
the same at bigger scale, with your documents stored on their servers.
