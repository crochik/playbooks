---
id: switchboard.5.7
path: switchboard
unit: "5.7"
title: Find models on Hugging Face
level: advanced
minutes: 9
runs_on: local
runs_in: app
summary: Search the largest library of open models for one that runs here, and know what you're taking.
---

## Read
Hugging Face hosts hundreds of thousands of open models. Switchboard's
list offers a few it tested; Browse Hugging Face… searches the rest, for
the formats this device runs.

## Predict
You find a model on Hugging Face that isn't in Switchboard's list. What's
true of it?

- It's checked and safe, or it wouldn't be there
- [x] It may work well, or call tools badly, or not fit; you find out
- It won't run in Switchboard

## Try it
Open: settings.models

Add a downloaded model and choose Browse Hugging Face…. Search for a model
family, such as "gemma" or "qwen". Use the format chips to show only files
this device runs, and open one to see its sizes.

## What happened
### If right
Right. Anyone can publish there. A model from the search is untested
here: check its size against your memory, its licence, and whether it
calls tools, by trying it.

### If wrong
Anyone can publish on Hugging Face, so a model from the search is
untested here. Check its size, its licence, and whether it calls tools,
by trying it.

## Read
Some models are behind a licence: the search shows them, but the
download needs you to accept the licence on Hugging Face and sign in to
your Hugging Face account. Searching needs no account.

## Check
Two files of the same model: Q8 at 8 GB and Q4 at 4.5 GB. You have 8 GB
of memory. Which one?

- [x] Q4: it fits with room for the window and your other apps
- Q8: better quality is worth it
- Both, to compare

### Why
Q8 would need all your memory before the window. Q4 loses a little
quality and leaves room to run.

## Local vs cloud
Every model you download runs free and private here. Searching sends
your search words to Hugging Face, and a download lets it see which file
you took, like any website.
