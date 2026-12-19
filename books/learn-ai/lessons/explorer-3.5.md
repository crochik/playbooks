---
id: explorer.3.5
path: explorer
unit: "3.5"
title: Memory that lasts
level: intermediate
minutes: 10
runs_on: local
runs_in: app
summary: Apps that "remember" you write notes and add them to every chat. Make a project, teach it something, and read the notes.
---

## Read
This lesson runs in Switchboard itself; I'll stay beside the app.

You saw in 3.1 that a model keeps nothing between chats. Yet some apps
seem to remember you. In Switchboard that's memory: notes in a file, added
to the instructions of every chat that uses them.

## Predict
Where does "memory" actually live?

- Inside the model, which learns about you
- [x] In a notes file the app adds to each chat
- On the model maker's servers

## Try it
Open: project.new
Wait for: a project is created

Make a project called "Cooking". Leave its memory on.

## Try it
Wait for: a reply

Start a chat in the project and say: Remember that I'm vegetarian and I
hate cilantro. The model will ask to save a note: read it, then allow it.

## Try it
Wait for: a new chat

Start a second chat in the same project.

## Try it
Wait for: a reply

Ask: Suggest a quick dinner for tonight.

## What happened
### If right
Right. The new chat knew because the app added the project's notes to its
instructions. The model itself didn't change at all.

### If wrong
The model didn't learn anything. The app wrote a note to the project's
notes file, and added the notes to the new chat's instructions.

## Try it
Open: project.settings
Wait for: nothing

Here are the project's settings. Find its memory: the notes are plain text,
and you can read, change or delete them.

## Check
You no longer hate cilantro. What's the surest fix?

- Tell the model to forget it in any chat
- [x] Edit the note in the project's memory
- Delete the project

### Why
The model can ask to remove a note, but editing the file yourself is
certain, and you can see exactly what's left.

## Local vs cloud
Memory works the same on every model. The notes stay on your device, but
with a cloud model they are sent to the provider with every chat in the
project, so keep private details out of them.
