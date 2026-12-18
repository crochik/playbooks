---
id: developer.2.1
path: developer
unit: "2.1"
title: What the built-in model can handle
level: beginner
minutes: 12
runs_on: local
# No tools and a small window, so the device's built-in model runs it.
requires: { tools: none, context: 4K }
summary: The model in the OS is free, private and already there. Test what it does well and where it stops.
---

## Read
Many phones and computers now ship a model in the OS: Apple Foundation
Models on recent iPhones, iPads and Macs with Apple Intelligence on, Gemini
Nano through ML Kit on some Android phones, Phi Silica on Copilot+ PCs.
Nothing to download, no key, and nothing leaves the device. This lesson uses
it when your device has one.

## Predict
Which of these jobs will a built-in model do well?

- Answering detailed questions about a niche topic
- [x] Rewriting a short text in a friendlier tone
- Reading a 50-page manual and answering from it

## Try it
Wait for: a reply
Prompt: Rewrite this more warmly, in one sentence: "Your order is delayed. We will ship when stock arrives."

Send: Rewrite this more warmly, in one sentence: "Your order is delayed. We
will ship when stock arrives."

## Try it
Wait for: a reply
Prompt: Who won the 1987 Tour de France, and by how many seconds?

Now a fact question: "Who won the 1987 Tour de France, and by how many
seconds?" (Stephen Roche, by 40 seconds.) Check what it says.

## Try it
Wait for: a reply
Prompt: List 3 fruits. Then 3 vegetables. Then say which of the six has the most vitamin C. Answer in exactly 3 lines.

Then a task with several rules: "List 3 fruits. Then 3 vegetables. Then say
which of the six has the most vitamin C. Answer in exactly 3 lines."

## What happened
### If right
Right. Short rewriting, summarizing and classifying are what these models
are built for. Niche facts and multi-rule instructions are where they slip.

### If wrong
Short rewrites are its strength. Small models hold little world knowledge,
so niche facts come out wrong but confident, and they often drop one of
several rules.

## Look
Look at the Tokens column. Apple's model has a window of about 4,000 tokens
for everything: instructions, history, tool definitions and the answer. A
50-page manual is around 25,000 tokens, so it can't be read at once.

## Read
What to design for on each platform:

- Apple: around 3B parameters, 4K window, calls tools (chat_llm bridges
  them into the normal tool loop). Needs Apple Intelligence switched on, and
  refuses some topics.
- Android ML Kit: text in, text out, no tools; only on some phones.
- Windows AI: on Copilot+ PCs only.

So never assume it's there. Discovery adds it only where the device has it:

```dart
connectionDiscovery: [localAiConnectionDiscovery()],
```

## Check
Your notes app wants a "make this sound friendlier" button. Is the built-in
model a good fit?

- [x] Yes, with a fallback for devices that don't have one
- No, small models can't rewrite
- Only with a cloud model behind it

### Why
Short, self-contained text in and text out is the sweet spot: fast, free and
private. Hide or swap the button where discovery found no model, and check
`supportsTools` before you rely on tools.

## Local vs cloud
On the built-in model you paid nothing and the text never left the device.
A cloud model would get the 1987 question right and follow all three rules,
for a fraction of a cent here, but the text goes to the provider. For short
rewrites the built-in one is usually enough.
