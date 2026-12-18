---
id: switchboard.2.2
path: switchboard
unit: "2.2"
title: Memory
level: intermediate
minutes: 8
runs_on: local
runs_in: app
summary: Let the model keep a short notes file about you, read it, and decide what stays in it.
---

## Read
Each chat starts from nothing: the model only knows what the app sends it.
Memory is a small file, memory.md, that Switchboard sends along with every
chat that has memory on. The model adds to it when you tell it something
worth keeping, and you can read and edit every line.

Memory is off until you turn it on in Settings, under Remember things
between chats. Then the brain button beside the message box turns it on or
off for that chat.

## Predict
You tell the model "I'm vegetarian" in one chat with memory on. Later you
start a new chat with memory on and ask for a dinner idea. What happens?

- It doesn't know; each chat starts fresh
- [x] It knows, because the note was saved and sent with the new chat
- It knows, because it remembers everything you ever typed

## Try it
Wait for: a reply

Turn memory on, then in a chat tell the model one harmless fact about how
you like answers, such as "I prefer metric units" or "Keep answers short".
It should save a note; a tool line shows when it does.

## Try it
Open: chat.new
Wait for: a reply

In this new chat, with memory on, ask something where that fact matters,
such as a recipe or a trip plan.

## What happened
### If right
Right. The fact crossed over because it's written in memory.md, which
rides along with every chat that has memory on. Nothing else from the first
chat came with it.

### If wrong
The model didn't remember the first chat. It read the note it saved in
memory.md, which rides along with every chat that has memory on. Nothing
else from the first chat came with it.

## Read
Open Manage memory from the brain button to see the notes. Delete any you
don't want; the model never sees a deleted note again. When the file fills
up, Switchboard can ask your own model to tidy it into fewer, shorter notes.

A project has its own shared notes, separate from yours, for every chat in
that project.

## Check
What should never go into memory?

- Your preferred units
- [x] A password or an API key
- The name of the project you're working on

### Why
Memory is sent with every chat that has it on, to whichever model answers,
cloud ones included. Keep it to things you'd be fine repeating to any of
them.

## Local vs cloud
Memory is a file on this device. Its notes are sent with each chat that
uses it, so with a cloud model the provider sees them too. A long memory
also takes room in a small model's window; keep it short.
