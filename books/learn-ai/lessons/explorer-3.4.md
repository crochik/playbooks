---
id: explorer.3.4
path: explorer
unit: "3.4"
title: Forgetting on purpose
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: "Two ways apps keep long chats going: slide the window, or squeeze the past into a summary. Try the second by hand."
---

## Read
When a chat outgrows the window, an app has two common tricks:

- **Sliding window**: keep the most recent messages and drop the oldest.
  Simple, but early details are gone for good.
- **Compaction**: ask the model to summarize the older part, and send the
  summary instead. Shorter, and the main points survive.

You'll do a compaction yourself.

## Try it
Prompt: I'm planning a birthday dinner for my sister Ana. She's allergic to walnuts and loves Thai food.
Wait for: 2 replies

Plan something with a few details. First: I'm planning a birthday dinner
for my sister Ana. She's allergic to walnuts and loves Thai food. Then
add: It's on the 14th, for 8 people, budget about $300.

## Try it
Prompt: Summarize everything I've told you so far in three bullet points, keeping every detail I'd need later.
Wait for: a reply

Now ask for the compaction: Summarize everything I've told you so far in
three bullet points, keeping every detail I'd need later.

## Predict
You'll start a new chat with only that summary. Will the model still know
about the walnut allergy?

- [x] Yes, if the summary kept it
- No, a new chat forgets everything
- Only if you mention walnuts again

## Try it
Wait for: a new chat

Copy the summary, then press New chat at the top.

## Try it
Prompt: Ana's birthday dinner: 14th, 8 people, about $300, allergic to walnuts, loves Thai food. Suggest a menu for the dinner.
Wait for: a reply

Paste the summary and ask: Suggest a menu for the dinner.

## What happened
### If right
Right. The new chat knows only the summary, and the summary is enough if
it kept what matters. That's compaction: a few lines replacing a long
history.

### If wrong
The new chat knows only what you pasted, and that's enough if the summary
kept the allergy. That's compaction: a few lines replacing a long history.

## Look
Compare the last request with the ones from the first chat: a fraction of
the tokens, with the key facts still there. Check the menu: if the summary
dropped the walnuts, so did the model.

## Check
Which trick risks losing an important early detail for good?

- [x] Sliding window
- Compaction
- Neither

### Why
A sliding window drops old messages whole. Compaction can lose details
too, if the summary skips them, but it's designed to keep what matters.

## Local vs cloud
Small models on the device need these tricks sooner, because their window
is small. On a cloud model a short history also saves money, since every
request bills for all of it. In Switchboard, Switchboard lesson 2.7 shows
the setting for long chats on small models.
