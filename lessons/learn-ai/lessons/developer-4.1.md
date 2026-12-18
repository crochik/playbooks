---
id: developer.4.1
path: developer
unit: "4.1"
title: Structured output
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: Your code needs fields, not prose. Ask for JSON, then check it every time.
layout: notebook
---

## Read
A feature that files support tickets needs a category and a priority it can
store, not a friendly paragraph. The usual way is to ask the model for JSON
and parse it:

```dart
final reply = await collectText(service.streamChat(messages: [
  ChatMessage(role: ChatRole.user, text: '$instructions\n\n$ticket'),
]));
final fields = jsonDecode(reply) as Map<String, dynamic>;
```

## Predict
You run the same "reply with only JSON" prompt three times. How often does
`jsonDecode` succeed on what comes back?

- Every time: you asked for JSON
- [x] Usually, but not always: extra words or code fences sneak in
- Never: models can't write JSON

## Try it
Wait for: a reply
Prompt: Reply with only JSON, no other text, with keys "category" (one of "billing", "bug", "account", "other") and "priority" (1 to 3, 3 is urgent). Ticket: "I was charged twice for my subscription this morning and need one refunded today."

Run Prompt 1, then press Run on it twice more. Look at each output's first
and last characters.

## What happened
### If right
Right. Most runs give clean JSON, but some wrap it in a code fence or add
"Here is the JSON:", and a plain `jsonDecode` throws on those.

### If wrong
It's usually but not always clean. Some runs wrap the JSON in a code fence
or add a sentence, and a plain `jsonDecode` throws on those.

## Try it
Wait for: a reply
Prompt: Reply with only JSON, no other text, with keys "category" (one of "billing", "bug", "account", "other") and "priority" (1 to 3, 3 is urgent). Ticket: "The app crashes every time I open a recipe with a video. I can still use my lists."

Run Prompt 2 a couple of times. Is the category always one of the four you
allowed, and is the priority always a number?

## Read
Treat the reply as untrusted input, the same as a web form:

1. Strip anything outside the outermost `{ … }`.
2. Parse, then check every field: allowed values, types, ranges.
3. On a failure, ask once more with the error ("priority must be 1 to 3"),
   then fall back to a default or a person.

Some backends can constrain the output to a JSON schema as it's generated,
so it can't break the shape. chat_llm's single-prompt API asks for one
where the backend supports it:

```dart
await inference.generate(InferenceRequest(
  prompt: ticket, system: instructions, jsonSchema: ticketSchema));
```

Check `structuredOutput` on the service's capabilities first; a schema
fixes the shape, not whether the values are right.

## Check
The model returns `{"category": "payments", "priority": 2}`. Your allowed
categories don't include "payments". What should your code do?

- Store it: the model knows best
- [x] Reject it and retry once with the allowed list, then fall back
- Crash, so you notice

### Why
Valid JSON can still hold a value your app doesn't know. Validate values,
not only the syntax, and keep a fallback so one odd reply never breaks the
feature. For labels with a fixed list, a decision model is often better
still (unit 5).

## Local vs cloud
Cloud APIs offer strict JSON modes that rarely break the shape, and bigger
models pick better values. Small local models drift more, so validation
matters most there, but the code you write is the same either way.
