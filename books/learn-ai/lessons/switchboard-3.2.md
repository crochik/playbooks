---
id: switchboard.3.2
path: switchboard
unit: "3.2"
title: "Who decides: tool approvals"
level: intermediate
minutes: 8
runs_on: local
summary: Which tool calls run on their own, which ask first, and how to change that.
layout: notebook
tools: [documents, outbox]
documents: [files/team.md, files/vendor-acme.md]
setup:
  instructions: >-
    You are the user's work assistant. Use search_documents and
    read_document to find what you need, and send_email to email people.
    Read every document that bears on the request before you answer, and
    look up addresses in the documents (the team's is in team.md) instead
    of asking the user.
---

## Read
When a model wants to use a tool, the app decides whether it runs. In
Switchboard each tool has a hint from whoever made it: read-only, additive
or destructive. By default, read-only tools run and the rest ask.

This lesson has two tools: one that reads your files and one that sends
email.

## Predict
You ask the model to email Acme's price to your team. Which calls will ask
you first?

- Every call, reading and sending
- [x] Only sending the email
- None; you asked for it, so it just runs

## Try it
Wait for: a reply
Prompt: Look up Acme's paper price in my documents and email it to my team.
Expect: It reads Acme's price from the documents and emails it to team@northwind.example.

Run Prompt 1. Reading the files happens on its own; when it wants to send,
Switchboard asks, in the same approval dialog as any chat. Choose Run, then check the outbox.

## What happened
### If right
Right. Reading your files ran without a word; only the email, which acts
in the world, asked first.

### If wrong
Reading your files ran without a word; only the email, which acts in the
world, asked first. Asking for something in your message doesn't approve
every step the model takes to do it.

## Read
In Switchboard you change this per tool in the chat's MCP servers panel:
Default, Always ask, Never ask, Off, and Always send. A project can set its
own rules for its chats, and Don't ask again on a prompt remembers your
answer.

## Check
A tool can delete files on a server. What's the safest setting that still
lets the model use it?

- Never ask
- Off
- [x] Always ask

### Why
Off means the model can't use it at all. Never ask lets it delete without
you seeing. Always ask keeps the tool useful and you in charge of each call.

## Local vs cloud
Approvals work the same on every model. Bigger cloud models pick tools more
reliably, so you'll answer fewer prompts for the wrong tool, but what each
call sends goes to the provider along with the chat.
