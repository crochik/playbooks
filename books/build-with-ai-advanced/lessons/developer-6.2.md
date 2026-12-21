---
id: developer.6.2
path: developer
unit: "6.2"
title: Chunk and index
level: advanced
minutes: 10
runs_on: local
summary: Search returns passages, not whole files. Where you cut decides what the model gets to read.
layout: notebook
tools: [documents]
documents: [files/dev/meeting-notes.md]
setup:
  instructions: >-
    You help the user with their team's meeting notes. Use search_documents
    and read_document to look things up.
---

## Read
A document is too coarse to search well: one vector for three months of
meeting notes says "a team talking about an app", and matches every query a
little. So an index cuts each document into passages and embeds each one.

## Predict
You cut the meeting notes into passages of about 300 tokens. Where should
the cuts fall?

- Every 1,200 characters exactly
- [x] At headings and paragraph breaks, with the heading kept on each passage
- After every sentence

## Try it
Wait for: a reply
Prompt: What did the privacy review ask for?

Run Prompt 1. Open the tool lines: the model probably searched, then read
the whole file to find one sentence.

## What happened
### If right
Right. A cut in the middle of a thought splits the answer across two
passages. Cutting at headings keeps each meeting together, and carrying the
heading ("March 3") tells the passage what it's about.

### If wrong
Cut at headings and paragraph breaks. A cut in the middle of a thought splits
the answer across two passages, and carrying the heading ("March 3") tells
each passage what it's about.

## Look
Find the `read_document` result: the whole file, about 2,500 tokens, to
answer from two sentences under "March 3". With passages, the request would
carry only that meeting.

## Read
chat_llm's `MarkdownChunker` does this: it cuts at headings and blank lines,
packs paragraphs up to 1,200 characters, never splits a code block, and
embeds each passage with its document title and heading in front.

```dart
SemanticIndex(
  embedder: embedder,
  chunker: const MarkdownChunker(maxChars: 1200),
  cache: FileVectorCache(Directory('$support/vectors')),
);
```

The cache keys each vector by its text's hash, so editing one meeting
re-embeds only that passage, and a relaunch embeds nothing.

## Check
A user edits one paragraph in a 40-page note. What does the index
re-embed?

- The whole note
- [x] Only the passages whose text changed
- Every note, to keep the vectors consistent

### Why
Embedding is the slow part on a phone. Hashing each passage's text means
unchanged passages keep their vectors. Switching embedding model, though,
re-embeds everything: vectors from different models can't be compared.

## Local vs cloud
Smaller passages mean smaller requests, which matters most on a small local
model's window and on a cloud model's bill. The index itself is the same
wherever the model runs, and it stays on the device.
