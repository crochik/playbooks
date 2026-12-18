---
id: switchboard.2.1
path: switchboard
unit: "2.1"
title: Projects and their instructions
level: intermediate
minutes: 8
runs_on: local
runs_in: app
summary: Group chats in a project that shares instructions and notes, so you stop repeating yourself.
---

## Read
A project groups chats about one thing. Its instructions go to the model in
every chat in it, and it keeps a shared notes file the model can read and
add to.

## Predict
You write "Answer in Spanish" in a project's instructions. Which chats does
it affect?

- Every chat in the app
- [x] Only the chats in that project
- Only the next message

## Try it
Open: project.new
Wait for: a project is created

Name the project and give it one short instruction, such as "Answer in
Spanish" or "Keep answers under three sentences".

## Try it
Wait for: a reply

Start a chat in the project (the palette's New chat in a project, or the
sidebar) and ask anything. Watch the instruction at work.

## What happened
### If right
Right. A project's instructions ride along with every chat in it, and no
others.

### If wrong
Only that project's chats get its instructions. Chats outside it are left
alone.

## Local vs cloud
Instructions take room in every request. Keep them short on small models on
the device, whose window is a few thousand words; cloud models have room to
spare.
