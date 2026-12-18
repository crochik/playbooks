---
id: switchboard.1.5
path: switchboard
unit: "1.5"
title: Attach a photo or file
level: beginner
minutes: 6
runs_on: local-cloud-optional
runs_in: app
summary: Send a photo or a document with a message, and learn which models can read what.
---

## Read
The Attach button in the chat's composer adds files to your next message:
photos, PDFs and text files. It only shows when the chat's model can take
files, and which kinds depends on the model.

## Predict
You attach a photo of a receipt and ask for the total. Which model can read
it?

- Any model
- [x] One that reads images, like most cloud models and some downloaded ones
- Only Built-in AI

## Try it
Wait for: a file is sent

Press Attach in the composer, pick a photo or a short document, and ask a
question about it. No Attach button? This model can't take files: switch
the chat to one that can from its model menu.

## Try it
Wait for: a reply

Read the answer, and check it against the file.

## What happened
### If right
Right. Reading images is a skill some models have and others don't, so the
app only offers Attach where the model can use it.

### If wrong
Not every model reads images: it's a skill some have and others don't, so
the app only offers Attach where the model can use it.

## Local vs cloud
A file you attach goes wherever the model runs: it stays here with a model
on the device, and goes to the provider with a cloud one. Mind that for
private documents.
