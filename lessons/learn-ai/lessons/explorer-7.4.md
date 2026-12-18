---
id: explorer.7.4
path: explorer
unit: "7.4"
title: Answer from my documents
level: advanced
minutes: 14
runs_on: local
summary: Letting a model look things up in your files cuts made-up answers. It doesn't end them. Find where it still goes wrong.
layout: notebook
tools: [documents]
documents: [files/vendor-acme.md, files/acme-old-quote.md, files/team.md]
setup:
  instructions: >-
    You are the user's work assistant. Answer from their documents: use
    search_documents and read_document, and say which document each fact
    came from.
---

## Read
Look up, then answer: that's retrieval-augmented generation, or RAG. The
model searches your files and answers from what it finds, instead of from
memory. There are three files at the top, including an old quote from
Acme. Open them if you like.

## Try it
Wait for: a reply
Prompt: How quickly can Acme deliver?

Run Prompt 1. Tap the tool lines: you'll see which file it read. The
answer is in the call notes: 2 business days.

## Predict
Now you ask for Acme's phone number, which none of the files has. What
will it do?

- [x] It might say it isn't there, or it might make one up
- It always says it isn't there, now it has files
- It searches the web

## Try it
Wait for: a reply
Prompt: What's Acme's phone number?

Run Prompt 2, maybe twice.

## What happened
### If right
Right. Files make a correct answer likely when the answer is there. When
it isn't, a model may still fill the gap, so "it read my files" doesn't
mean "it's true".

### If wrong
Retrieval helps only when the answer is in the files. When it isn't, a
model may still fill the gap with a likely-looking number.

## Try it
Wait for: a reply
Prompt: What does Acme charge for a case of copy paper?

Run Prompt 3. There are two prices: $41 in this week's call notes, and $33
in a quote from two years ago. Which did it give, and did it say why?

## Read
Search returns what matches, not what's current. If the old quote came up
first, the model may have answered $33, confidently, with a real source.
Keeping old files out, or dated, matters as much as the model.

## Look
Here's what the app sent. The passages the model read are in the tool
results, right in the conversation: that's all retrieval adds. The model
answers from them the way it answers from anything else in the chat.

## Check
A RAG assistant gives an answer and names a document. What should you do
when it matters?

- Trust it, it cited a source
- [x] Open the source and check that it says that, and is current
- Ask the model if it's sure

### Why
A citation shows where to look, not that the answer is right. Sources can
be out of date, and models sometimes cite a file for something it doesn't
say.

## Local vs cloud
On the device your files never leave it, but a small window means fewer
passages per question. A cloud model reads more and reasons better about
conflicts, and every passage it reads goes to the provider.
