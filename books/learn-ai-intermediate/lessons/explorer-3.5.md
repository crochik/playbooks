---
id: explorer.3.5
path: explorer
unit: "3.5"
title: Memory that lasts
level: intermediate
minutes: 10
runs_on: local
requires: { tools: basic, context: 4K }
setup:
  memory: true
summary: Apps that "remember" you write notes and add them to every chat. Teach one something, start a new chat, and read the notes.
---

## Read
You saw in 3.1 that a model keeps nothing between chats. Yet some apps
seem to remember you. What they have is notes in a file, added to the
instructions of every chat. This practice chat has that turned on, with a
notes file of its own that goes away with the lesson.

## Predict
Where does "memory" actually live?

- Inside the model, which learns about you
- [x] In a notes file the app adds to each chat
- On the model maker's servers

## Try it
Wait for: a reply
Prompt: Remember that I'm vegetarian and I hate cilantro.

Say: Remember that I'm vegetarian and I hate cilantro. The model asks to
save a note, maybe one for each: read what it wrote, then allow it. If it
only says it will remember, ask it to save a note.

## Try it
Wait for: a new chat

Start a new chat with the button at the top. The first one is gone from
the model's view.

## Try it
Wait for: a reply
Prompt: Suggest a quick dinner for tonight.
Expect: it suggests a dinner with no meat or fish

Ask: Suggest a quick dinner for tonight.

## What happened
### If right
Right. The new chat knew because the app added the notes to its
instructions. The model itself didn't change at all.

### If wrong
The model didn't learn anything. The app wrote a note to its
notes file, and added the notes to the new chat's instructions.

## Look
This is what the app sent. In the latest request, the instructions include
your notes, though you never typed them in this chat.

## Try it
Open: settings.memory
Wait for: nothing

Here are the notes themselves. They are plain text: read them, and try
Edit file to change one.

## Check
You no longer hate cilantro. What's the surest fix?

- Tell the model to forget it in any chat
- [x] Edit the note yourself
- Start a new chat

### Why
The model can ask to remove a note, but editing the file yourself is
certain, and you can see exactly what's left.

## Local vs cloud
Memory works the same on every model. The notes stay on your device, but
with a cloud model they are sent to the provider with every chat, so
keep private details out of them.
