---
id: developer.1.2
path: developer
unit: "1.2"
title: The history you send
level: beginner
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: The model keeps nothing between calls. Your code sends the whole conversation every time.
---

## Predict
Your app calls `streamChat` with only the newest message, like a search box
would. The user had said their name two messages ago. Does the model know it?

- Yes, it remembers the earlier calls
- [x] No, it only sees what this call sends
- Only if you reuse the same `LlmService` object

## Try it
Wait for: a reply
Prompt: My name is Sam and I'm building a recipe app.

Send "My name is Sam and I'm building a recipe app."

## Try it
Wait for: a reply
Prompt: What's my name, and what am I building?

Now send "What's my name, and what am I building?" It knows.

## Look
Pick the last request. It carries your first message, the model's first
reply and your new question. The chat sent all of it. That's what
`ChatController` does for you, from the session's messages:

```dart
service.streamChat(
  messages: session.messages,   // every turn so far, oldest first
  tools: tools,
  systemPrompt: instructions,
);
```

## What happened
### If right
Right. The model has no memory of earlier calls. It "remembered" because the
app sent the earlier messages again.

### If wrong
It only sees what each call sends. It "remembered" because the app sent the
earlier messages again, as the last request shows.

## Try it
Wait for: a new chat

Press New chat. That's a new `ChatSession` with an empty message list.

## Try it
Wait for: a reply
Prompt: What's my name?

Ask "What's my name?" in the new chat. With nothing earlier in the list, it
can't know.

## Check
A user complains your assistant "forgot" what they said an hour ago in a long
chat. What's the likely cause?

- The model's memory expired
- [x] Your code stopped sending the older messages, or they no longer fit
- The API key changed

### Why
Forgetting is always about what was sent. Long chats get trimmed to fit the
model's window (unit 4.2 covers how). Apps that remember across chats save
notes and send them in the instructions; that's what chat_llm's memory and
projects do.

## Local vs cloud
Cloud models don't remember either. Because every call re-sends the history,
a long chat costs more on a cloud model with every turn: you pay for all the
input tokens again. Prompt caching (on Anthropic, OpenAI and Gemini) makes
the repeated part cheaper, not free.
