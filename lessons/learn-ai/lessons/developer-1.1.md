---
id: developer.1.1
path: developer
unit: "1.1"
title: One call and its stream of events
level: beginner
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: A reply isn't one string. See the events a single call streams back, and what ends it.
---

## Read
Every model in chat_llm sits behind one interface, `LlmService`. Its one
interesting method takes the conversation and returns a stream:

```dart
final stream = service.streamChat(
  messages: [ChatMessage(role: ChatRole.user, text: 'Name three rivers.')],
  systemPrompt: 'Answer in one line.',
);
```

## Predict
What comes back from that call?

- The whole reply, once it's finished
- [x] Small pieces of text as they're written, then a "done" event
- One event per sentence

## Try it
Wait for: a reply
Prompt: Name three rivers in Europe, one line each.

Send "Name three rivers in Europe, one line each." Watch the reply appear: the
chat draws each piece of text as it arrives.

## What happened
### If right
Right. The model writes a few characters at a time, and the stream hands you
each piece as soon as it exists.

### If wrong
It streams. The model writes a few characters at a time, and you get each
piece as soon as it exists, then one event that says it's done.

## Read
The stream carries a handful of event types, the same for every backend:

```dart
await for (final event in stream) {
  switch (event) {
    case LlmTextDelta(:final text): buffer.write(text);
    case LlmReasoningDelta(): break;          // thinking, when shown
    case LlmToolCallEvent(:final call): pending.add(call);
    case LlmDone(:final stopReason, :final usage): finish(stopReason, usage);
    default: break;
  }
}
```

Exactly one `LlmDone` ends it, with a stop reason and, when the backend
reports it, token usage. A failure comes as an `LlmException` instead.

## Look
This is the request the practice chat sent: your message, and the chat's
instructions above it. That list is all `streamChat` received. Notice there's
no "session" or id telling the model who you are.

## Check
Your app shows a spinner until the reply is complete. Which event should hide
it?

- The first `LlmTextDelta`
- [x] `LlmDone`
- When the text ends with a full stop

### Why
Text can pause, and a reply can end in a tool call with no text at all.
`LlmDone` always comes exactly once, with the reason it stopped
(`end`, `toolCalls`, `maxTokens`, `cancelled`). Cancelling your subscription
stops the request too.

## Local vs cloud
The stream looks the same from Apple's built-in model, a downloaded Gemma or
a cloud API: chat_llm turns each vendor's wire format into these events. On
this device the words never left it. A cloud model streams over the network,
so the first piece arrives after a round trip, and the provider sees every
message you send.
