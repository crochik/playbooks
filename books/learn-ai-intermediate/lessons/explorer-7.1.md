---
id: explorer.7.1
path: explorer
unit: "7.1"
title: Meaning as numbers
level: intermediate
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: An embedding turns a sentence into a list of numbers, so "close in meaning" becomes "close on a map". Predict which sentences land together.
---

## Read
Search by meaning starts with an embedding model. It reads a sentence and
gives back a list of numbers, a point on a map with hundreds of
directions. It's trained so that sentences that mean similar things land
near each other. Some are small enough to run on your own device
(EmbeddingGemma, or the one built into Apple devices).

## Predict
Which sentence lands closest to "My car won't start"?

- "My cart won't start"
- [x] "The automobile is dead this morning"
- "I love starting my day with a drive"

## What happened
### If right
Right. "Automobile is dead" shares almost no words with "car won't start",
but means nearly the same, so their points sit close together. "Cart" is
one letter away and means something else.

### If wrong
Shared words and letters don't decide it; meaning does. "Automobile is
dead" shares almost no words with "car won't start" but means nearly the
same, so their points sit close together.

## Predict
And which lands closest to "How do I cancel my subscription?"

- "How do I cancel my flight?"
- [x] "I want to stop paying every month"
- "Subscription boxes make great gifts"

## What happened
### If right
Right. Embeddings capture what a sentence is about and what the person
wants, not just its topic words.

### If wrong
The one that shares words isn't the closest. "Stop paying every month" is
what cancelling a subscription means, and embeddings capture that.

## Read
Embeddings aren't perfect. They mix up opposites that share a topic ("I
love this phone" and "I hate this phone" are about the same thing and can
land near each other), and small models know fewer rare words and
languages.

## Check
Why can a search by meaning find a note that contains none of your words?

- It guesses
- [x] Your question and the note land near each other on the map
- It looks the words up in a dictionary

### Why
The search turns your question into a point and returns the notes whose
points are nearest, whatever words they use. Lesson 7.2 puts that to work.

## Local vs cloud
Embedding models are small, so they run well on the device: your notes are
mapped without leaving it, for free. Cloud embedding models are cheap and
a bit better, but every note you index goes to the provider.
