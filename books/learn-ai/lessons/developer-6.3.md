---
id: developer.6.3
path: developer
unit: "6.3"
title: Blend keyword and meaning search
level: advanced
minutes: 8
runs_on: local
summary: Meaning search misses exact codes and names; keyword search misses synonyms. Use both.
layout: notebook
tools: [documents]
documents: [files/dev/handbook-travel.md, files/dev/handbook-office.md, files/dev/handbook-leave.md]
setup:
  instructions: >-
    When asked to search, call search_documents with exactly the query the
    user gives, then list the documents it returned and nothing else.
---

## Predict
A user types "EXP4471", an expense code from the travel handbook. Which search
finds it more reliably?

- [x] Keyword search
- Meaning search
- Both equally

## Try it
Wait for: a reply
Prompt: Search for "EXP4471".

Run Prompt 1. This lesson's search is keyword only.

## What happened
### If right
Right. Codes, names and part numbers have no "meaning" for an embedding to
capture; exact letters are what matter.

### If wrong
Keyword search wins here. Codes, names and part numbers have no "meaning"
for an embedding to capture; exact letters are what matter.

## Read
So keep both. Their scores aren't on the same scale, so blend the rankings
by position instead, with reciprocal rank fusion:

```dart
final fused = reciprocalRankFusion([
  keywordHits.map((h) => h.path).toList(),
  (await index.search(query)).map((h) => h.id).toList(),
]);
```

Items near the top of both lists come first, and an item only one list found
still gets in. The other common choice: show meaning matches as their own
group under the exact ones.

## Check
Your meaning search returns weak matches for "parking", like a note about
desks. What's the fix?

- Turn meaning search off
- [x] Set a minimum score, tuned on your own documents
- Use a bigger embedding model

### Why
Every passage gets some score, so without `minScore` everything is a match.
With EmbeddingGemma, related passages tend to score above about 0.4 and
unrelated ones around 0.2, but tune it on your content.

## Local vs cloud
Both searches run on the device, free, at a few milliseconds for thousands
of passages. Nothing here needs the cloud.
