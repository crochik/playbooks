---
id: developer.2.2
path: developer
unit: "2.2"
title: What a downloaded model adds
level: intermediate
minutes: 12
runs_on: local
summary: A model your app downloads brings tools, a bigger window and pictures, for gigabytes and memory.
layout: notebook
tools: [documents]
documents: [files/dev/meeting-notes.md]
setup:
  instructions: >-
    You help the user with their team's documents. Use search_documents and
    read_document to find what you need, and quote dates and names exactly.
---

## Read
A downloaded model is a file your app fetches once, such as Gemma 4 E2B
(about 2.6 GB). This lesson runs on one when you have it. It calls tools, has
a 32K-token window on a computer (16K on a phone), and reads pictures.

The notebook holds one file: three months of a team's meeting notes, about
2,500 tokens.

## Predict
You ask it which option the team chose for offline editing, and why. What
will it do?

- Answer from what it already knows
- [x] Search the notes, read them, and answer from them
- Say it can't read files

## Try it
Wait for: a reply
Prompt: In the meeting notes, what did the team decide about offline editing, who owns it, and what was the conflict rule?

Run Prompt 1. Open the tool lines under the reply to see what it searched
for and what each call returned.

## What happened
### If right
Right. It asked for the documents through tools, and the app ran them. The
answer should name February 17, Priya, and "last edit wins".

### If wrong
It used the tools: it searched, read the file, and answered from it. Check
the answer for February 17, Priya, and "last edit wins".

## Look
Find the `read_document` result: the whole file went into the request. That
fits easily in a 32K window. On a 4K built-in model it would fill most of
it, and chat_llm would cut the tool result to leave room for the answer.

## Read
What a downloaded model costs you as the app's developer:

- Download: 2 to 4 GB for a model that calls tools well. Ask before using
  mobile data, and let it resume.
- Memory: roughly the file size again while it runs. On phones with 6 GB
  or less, offer a smaller model (Gemma 3 1B, Qwen3 1.7B).
- First load takes seconds; keep the engine warm between calls.

The model store tells you which suggestions meet what your feature needs:

```dart
ModelSuggestionList(
  requirements: const ModelRequirements(
      tools: ModelToolSupport.basic, minContextTokens: 16384),
  onChosen: onChosen,
);
```

## Check
Your app's assistant searches the user's notes with tools. Which model
should it suggest on a phone with 8 GB of memory?

- The built-in model, always
- [x] A downloaded tool-calling model like Gemma 4 E2B, with the built-in one as a fallback
- Only a cloud model

### Why
Tools and a 16K window are the floor for a notes assistant. Gemma 4 E2B
meets it on most recent phones; the built-in model can still handle quick
rewrites where nothing was downloaded.

## Local vs cloud
The notes never left this device, and the run cost nothing. A cloud model
would answer the same question about as well; it pulls ahead on dozens of
documents, many tools or long reasoning, and every file it reads goes to the
provider.
