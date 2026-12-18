---
id: explorer.3.1
path: explorer
unit: "3.1"
title: It doesn't remember
level: beginner
minutes: 8
runs_on: local
# No tools, so the device's built-in model can run it too.
requires: { tools: none, context: 4K }
summary: Does the model remember you? See what is really sent each turn.
---

## Predict
If you tell the model your name, then open a brand-new chat, will it still
know your name?

- Yes
- [x] No
- Only in some apps

## Try it
Wait for: a reply
Prompt: My name is Sam and I like hiking.

Tell it your name and one thing you like.

## Try it
Wait for: a new chat

Press New chat at the top.

## Try it
Wait for: a reply
Prompt: What's my name?
Expect: In the new chat, the model says it doesn't know the user's name.

Ask: What's my name?

## What happened
Judge: In the chat where the user asks "What's my name?", did the model say it doesn't know their name?

### If yes
It didn't know. The new chat started empty, so the name you gave in the
first chat never reached it. So how did it know your name in the first
chat?

### If no
It answered with a name, or a guess. Read its reply: if it got your name
right, the app gave it something from the first chat (some apps keep a
memory of you); if not, it made one up, which models do rather than admit
they don't know. Either way, the model itself remembers nothing between
chats. So how did it know your name in the first chat?

## Look
Here is everything the app sent. The first requests carried the whole first
chat; the last one carries only the new chat. The app sends the conversation
every time, and the model keeps nothing between requests.

## Predict
Send three more messages. What happens to the size of each request?

- It stays about the same
- [x] It grows with every message
- It gets smaller

## Try it
Wait for: 3 replies
Prompt: Tell me one fun fact about owls.

Send three short messages, and watch the Tokens column.

## What happened
### If right
Right. Each request carries everything said so far.

### If wrong
It grows. Each request carries everything said so far.

## Check
Why did it know your name in the first chat?

- It remembers each person
- [x] The app re-sent the earlier messages
- It looked you up

### Why
Apps that seem to remember you save notes and add them to what they send. In
Switchboard that is called memory.

## Local vs cloud
Cloud models don't remember either. A long chat costs more on a cloud model,
because every request re-sends the whole history.
