---
id: developer.4.2
path: developer
unit: "4.2"
title: Context limits and policies
level: intermediate
minutes: 12
runs_on: local
summary: Every request must fit the model's window. Decide what happens when a chat outgrows it.
tools: [documents]
documents: [files/dev/meeting-notes.md]
setup:
  instructions: >-
    You help the user with their team's meeting notes. Use read_document to
    read them before answering.
---

## Read
A model's window is the most text one request can hold: the instructions,
tool definitions, the whole history and room for the answer. Small local
models have 4K to 32K tokens; cloud models, 200K or more. A chat that keeps
going will outgrow a small one.

## Try it
Wait for: a reply
Prompt: Read the meeting notes and tell me in one line what the team decided on February 17.

Send "Read the meeting notes and tell me in one line what the team decided
on February 17."

## Try it
Wait for: a reply
Prompt: Who raised the accessibility issue, and when?

Ask a follow-up: "Who raised the accessibility issue, and when?"

## Try it
Wait for: a reply
Prompt: What did the privacy review ask for?

And one more: "What did the privacy review ask for?"

## Look
Watch the Tokens column: the request that read the file jumped by about
2,500 tokens, and every request after it carries that file again, because
it's part of the history now.

## Predict
On a phone model with a 4K window, the next request won't fit. What does
chat_llm do by default?

- Delete the oldest messages from the chat
- [x] Send it whole, and the backend refuses or cuts it
- Switch to a cloud model

## What happened
### If right
Right. The default, `ContextPolicy.none`, changes nothing: what to forget is
your app's decision, so it's opt-in.

### If wrong
By default it sends the request whole (`ContextPolicy.none`), and the model
refuses or cuts it. What to forget is your app's decision, so it's opt-in.

## Read
Turn a policy on, and the chat acts at 80% of the window:

```dart
ChatStackConfig(
  contextPolicy: ContextPolicy.defaults,   // ask first, 80% → 50%
  // or ContextPolicy(defaultMode: ContextMode.slide, keepToolResults: 2)
);
```

- `ask` shows a banner: forget the oldest messages, or not now.
- `slide` first shrinks old tool results to a one-line note (the model can
  call again), then stops sending the oldest exchanges.
- Compacting has the model write short notes on the chat so far, and starts
  a new part from them.

Cuts move in big steps on purpose: each cut changes the start of the
prompt, and the backend's cached prefix has to be read again.

## Check
A 3,000-token tool result arrives on a 4K model. What does chat_llm do even
without a policy?

- Sends it whole and fails
- [x] Trims it to fit, with a note saying it was cut
- Drops it

### Why
Oversized tool results are cut where the backend would fail, with a note so
the model knows it saw part. `ChatView(showContextMeter: true)` shows how
full the window is, part by part, so people see the limit coming.

## Local vs cloud
A cloud model's big window makes this rare, but every token in it is billed
on every turn, so sliding saves money there too. On a phone, a smaller
prompt also means a faster first token.
