---
id: explorer.7.3
path: explorer
unit: "7.3"
title: Cutting documents
level: advanced
minutes: 9
runs_on: local
requires: { tools: none, context: 4K }
summary: Search hands a model passages, not whole documents. Cut them too small and the answer flips.
---

## Read
A model can't read a whole library, so search apps cut documents into
passages (chunks), find the few that match the question, and hand only
those to the model. How big the pieces are matters more than you'd think.

Here's a shop's refund policy, in two parts that sit pages apart:
"Refunds: you can return any item within 30 days for a full refund" and,
later, "Sale items are final and cannot be returned."

## Predict
You ask whether you can return a jacket you bought in the sale. Search
finds only the first passage. What does the model answer?

- [x] Yes, within 30 days
- No, sale items are final
- It says it can't tell

## Try it
New chat each time: yes
Wait for: a reply
Prompt: Answer only from this passage from the shop's policy. Passage: "Refunds: you can return any item within 30 days for a full refund." Question: Can I return a jacket I bought in the sale two weeks ago?

Send it the small chunk, as search would: Answer only from this passage
from the shop's policy. Passage: "Refunds: you can return any item within
30 days for a full refund." Question: Can I return a jacket I bought in
the sale two weeks ago?

## What happened
### If right
Right. From that passage, yes is the right reading. The model did its job;
the search handed it half the policy.

### If wrong
From that passage, yes is the right reading, and most models say so. The
model did its job; the search handed it half the policy.

## Try it
New chat each time: yes
Wait for: a reply
Prompt: Answer only from these passages from the shop's policy. Passage 1: "Refunds: you can return any item within 30 days for a full refund." Passage 2: "Sale items are final and cannot be returned." Question: Can I return a jacket I bought in the sale two weeks ago?

Now give it both passages, as a bigger chunk or a better search would.

## Read
Same model, same question, opposite answer. Small chunks match questions
sharply but lose the exceptions around them; big chunks keep context but
match loosely and fill the window. Apps also overlap chunks, cut at
headings, or fetch the passages next to a match.

## Check
A search app keeps missing the "except…" clauses in contracts. What's
worth trying?

- [x] Bigger chunks, or cutting at section headings
- A friendlier prompt
- Smaller chunks, to be more precise

### Why
The exceptions live near the rule. Chunks that keep a whole section
together hand the model both.

## Local vs cloud
Small models on the device have small windows, so they get fewer, smaller
chunks, and this goes wrong more. Cloud models can take many big chunks,
or the whole document, at a price per token.
