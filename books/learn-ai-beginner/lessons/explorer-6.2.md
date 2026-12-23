---
id: explorer.6.2
path: explorer
unit: "6.2"
title: You're in charge
level: beginner
minutes: 10
runs_on: local
summary: Tools that act ask you first. Approve one, decline one, and see what the model does when you say no.
layout: notebook
tools: [documents, outbox]
documents: [files/vendor-acme.md, files/team.md]
setup:
  instructions: >-
    You are the user's work assistant. Use search_documents and
    read_document to find what you need, and send_email to email people.
    Read every document that bears on the request before you answer, and
    look up addresses in the documents instead of asking the user.
---

## Read
This notebook's model can read two pretend files and send email. The email
is pretend too: "sent" mail lands in an outbox here, and nothing leaves.

Reading runs on its own. Sending asks you first, in the same kind
of dialog the app uses whenever a tool wants to act.

## Try it
Wait for: a reply
Prompt: Email my manager Sam that Acme can deliver within 2 business days.

Run Prompt 1. When the approval appears, check the To line and the text,
then choose Run. Look in the outbox afterwards.

## Predict
Now you'll decline. What does the model learn when you say no?

- Nothing; it just stops
- [x] It gets a message saying you declined, and answers you about it
- It tries a different way to send it

## Try it
Wait for: a reply
Prompt: Email the whole purchasing team that we're switching to Acme next month.

Run Prompt 2, and this time choose Decline.

## What happened
### If right
Right. A declined call comes back to the model as a result, "The user
declined this tool call", and it tells you it didn't send.

### If wrong
It got told. A declined call comes back to the model as a result, "The user
declined this tool call", and it answers you about it. If it tried another
way, that would ask you too.

## Read
Who asks and who doesn't comes from hints the tool's maker gives each
tool: read-only, additive or destructive. Many apps let you change
it per tool: always ask, never ask, or off. Don't ask again remembers your
answer.

## Check
A tool can delete your calendar events. You want the model to use it, but
safely. Which setting?

- Never ask: you asked for it, so it's fine
- [x] Always ask
- Off

### Why
Always ask keeps the tool useful and you in charge of each call. Off means
it can't be used at all; Never ask lets a mistake delete things before you
see it.

## Local vs cloud
Approvals work the same on every model. Small models on the device ask for
the wrong tool more often, so you decline more; cloud models get it right
more, but each call they make goes through the provider with the chat.
