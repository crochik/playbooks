---
id: developer.6.1
path: developer
unit: "6.1"
title: Embeddings on the device
level: advanced
minutes: 12
runs_on: local
summary: Keyword search matches letters. Embeddings match meaning, and a small model on the device can make them.
layout: notebook
tools: [documents]
documents: [files/dev/handbook-travel.md, files/dev/handbook-office.md, files/dev/handbook-leave.md]
setup:
  instructions: >-
    When asked to search, call search_documents with exactly the query the
    user gives, then list the documents it returned and nothing else.
---

## Read
This lesson's `search_documents` tool is a plain keyword search, like most
apps have: it looks for the query's words inside each document. The three
files are a company handbook.

## Predict
You search for "vacation". The leave handbook covers annual leave and public
holidays. Will keyword search find it?

- Yes, it's obviously about vacations
- [x] No: the word "vacation" isn't in it
- Only if you spell it right

## Try it
Wait for: a reply
Prompt: Search for "vacation".

Run Prompt 1 and open the tool line to see what the search returned.

## What happened
### If right
Right. The leave handbook says "annual leave" and "holidays", never
"vacation", so a search for letters finds nothing.

### If wrong
Nothing: the leave handbook says "annual leave" and "holidays", never
"vacation", so a search for letters finds nothing.

## Try it
Wait for: a reply
Prompt: Search for "car".

Now run Prompt 2. The travel handbook has a section on driving your own
automobile. Look at what "car" matches instead: carpets, access cards,
"carry over".

## Read
An embedding model turns a passage into a list of numbers (a vector) so that
texts with similar meaning get nearby vectors. "car" lands next to
"automobile" and far from "carpet". Search embeds the query the same way and
ranks passages by how close they are.

```dart
final embedder = await LocalEmbedders.best();   // Apple's, or EmbeddingGemma
final index = SemanticIndex(embedder: TruncatedEmbedder(embedder!, 256));
await index.upsertAll({for (final d in docs) d.path: d.text});
final hits = await index.search('vacation', minScore: 0.35);
```

## Check
Why does EmbeddingGemma need a download while Apple's embedder doesn't?

- Apple's runs in the cloud
- [x] Apple ships a sentence embedder in the OS; EmbeddingGemma is a 165 MB model your app fetches
- EmbeddingGemma is only for servers

### Why
On iPhones and Macs the OS already has a sentence embedder, so semantic
search costs nothing to start. EmbeddingGemma is better for retrieval and
covers many languages in one space, and runs on every native platform, for a
one-time download. `LocalEmbedders.best()` uses whichever is ready.

## Local vs cloud
Embedding runs well on a phone: tens of milliseconds a passage, and the text
never leaves it. Cloud embedding APIs are cheap per call, but every document
goes to the provider, and you pay again whenever you re-embed. For a
person's own notes, local is usually the right default.
