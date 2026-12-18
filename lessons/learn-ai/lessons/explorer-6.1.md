---
id: explorer.6.1
path: explorer
unit: "6.1"
title: The model asks, the app acts
level: beginner
minutes: 9
runs_on: local
summary: A model can't do anything by itself. Watch it ask the app to look something up, and see what really happens.
tools: [documents]
documents: [files/vendor-acme.md, files/team.md]
setup:
  instructions: >-
    You are the user's work assistant. Use search_documents and
    read_document to look things up in their documents.
---

## Read
In this chat the model has two tools: one searches your documents, one
reads a document. (There are two pretend files: notes on a paper supplier,
and your team's addresses.) It has no clock and no internet.

## Predict
When the model "uses a tool", who actually runs it?

- The model runs it itself
- [x] The app runs it, and hands the result back
- The model maker's servers

## Try it
Wait for: a reply
Prompt: What time is it right now?

First something it has no tool for. Ask: What time is it right now?

## Read
It can't know: it has no clock, so it either says so or guesses from its
instructions or training. A model only knows what's in the chat.

## Try it
Wait for: a reply
Prompt: How much does Acme charge for copy paper, and how fast do they deliver?

Now something it can look up: How much does Acme charge for copy paper,
and how fast do they deliver? Watch the tool line above the answer, and
tap it to see what the model asked for and what came back.

## What happened
### If right
Right. The model wrote a request, "search_documents for Acme", and
stopped. The app ran the search and put the result in the chat, and the
model answered from it.

### If wrong
The model can only write text. It wrote a request, "search_documents for
Acme", and stopped. The app ran the search and put the result in the
chat, and the model answered from it.

## Look
Here is every request. Find the one after the tool call: it carries the
model's request and the tool's result as two more messages. A tool call is
just text going back and forth; the app does the work in between.

## Check
A model "sends an email" in some app. What really sent it?

- The model, over the internet
- [x] The app, after the model asked it to
- Your email provider, on its own

### Why
The model only writes the request. The app decides whether to run it, and
can ask you first (lesson 6.2).

## Local vs cloud
Small models on the device handle a few clear tools well; cloud models
juggle many and plan several calls ahead. Either way, the app runs the
tool, and a tool may go online even when the model doesn't.
