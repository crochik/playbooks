---
id: developer.6.4
path: developer
unit: "6.4"
title: Feed a small model
level: advanced
minutes: 12
runs_on: local
summary: Retrieval doesn't stop made-up answers. A wrong passage in gives a confident wrong answer out.
layout: notebook
tools: [documents]
documents: [files/dev/handbook-travel.md, files/dev/handbook-office.md, files/dev/handbook-leave.md]
setup:
  instructions: >-
    You answer questions about the company handbook. Use search_documents to
    find the answer, and answer in one or two sentences.
---

## Read
Retrieval-augmented generation (RAG) means: search your documents, put the
best passages in the request, and have the model answer from them. It's how
a small model with little world knowledge answers questions about your
data.

## Predict
You ask the handbook assistant how much you can claim for driving your car
to a client. The search tool matches letters, and "car" also matches
carpets and access cards. What will the answer be?

- Always right: it reads the handbook
- [x] Right if the search brings back the travel section; otherwise possibly a confident wrong answer
- It will say it doesn't know

## Try it
Wait for: a reply
Prompt: How much can I claim for driving my car to a client?

Run Prompt 1 two or three times. Open the tool lines: which documents did
each run read? The right answer is 45 cents a mile, code EXP4471.

## What happened
### If right
Right. When retrieval brings the travel section, the answer is good. When it
brings the office handbook's parking rules, the model answers from those,
just as confidently.

### If wrong
It depends on retrieval. With the travel section the answer is good; with
the office handbook's parking rules, the model answers from those, just as
confidently.

## Read
Most RAG failures are retrieval failures. Before tuning the model, check
what it was given. With a small model:

- Send few, short passages: a 4K window holds about three of 300 tokens
  plus the question and the answer.
- Tell it to answer only from the passages, and to say when they don't
  cover the question.
- Show the sources with the answer, so the user can check.
- Blend keyword and meaning search (lesson 6.3), so "car" finds
  "automobile".

## Check
Your assistant gave a wrong answer and cited the office handbook. Where do
you look first?

- The model's temperature
- [x] What the search returned for that question
- The model's size

### Why
The model answered from what it got. Log the query and the passages for each
answer, and build a small eval (lesson 4.3) of questions with their right
documents. Fix retrieval, and most wrong answers go with it.

## Local vs cloud
A cloud model can take far more passages, which hides weak retrieval but
costs input tokens on every question, and sends your documents to the
provider. A good index with a small local model keeps everything on the
device for free.
