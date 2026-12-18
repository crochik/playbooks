---
id: switchboard.2.7
path: switchboard
unit: "2.7"
title: Long chats on small models
level: intermediate
minutes: 9
runs_on: local
runs_in: app
summary: Watch a chat fill a model's window, then choose between compacting it and forgetting the oldest messages.
---

## Read
A model reads the whole chat on every turn, and it can only read so much
at once: its window. Small models on the device often have 4K to 32K
tokens, a few pages to a short book.

Switchboard shows how full the window is with the context meter beside the
message box. Tap it to see what takes the room: the system prompt, tools
and the conversation.

## Predict
A chat reaches the end of the window. What does Switchboard do?

- Deletes the chat
- The model silently forgets random messages
- [x] Asks you: compact it, forget the oldest messages, or not now

## Try it
Open: chat.new
Wait for: 3 replies

Use your smallest model, such as Built-in AI. Paste a long text, an
article or a few pages of notes, and ask about it a few times. Watch the
meter climb after each reply.

## What happened
### If right
Right. When the chat is close to full, a banner asks what to do, and you
can tell it to do the same from now on. It never cuts without saying so.

### If wrong
Nothing is lost silently. When the chat is close to full, a banner offers
to compact it or forget the oldest messages, and can remember your choice.

## Read
**Compact** has the model summarize the chat so far and carries on in a new
part that starts from that summary. The earlier part stays in the chat
list; go back to it if the summary missed something.

**Forget the oldest messages** keeps the chat as it is on screen, but stops
sending the oldest exchanges to the model. Your first message stays if it
is short.

You can compact any time from the chat's ⋯ menu.

## Check
You're working through a long contract and the details of page 1 matter
to the end. Which is safer?

- Forget the oldest messages
- [x] Compact, then check the summary kept what matters
- Neither; just keep going

### Why
Forgetting drops page 1 entirely. A summary keeps the gist, and you can
read it and go back to the earlier part if it lost a detail.

## Local vs cloud
Cloud models have windows of hundreds of thousands of tokens, so this
rarely comes up there, but each turn bills the whole chat as input again.
On the device, room is tight and free, so compacting early is the habit.
