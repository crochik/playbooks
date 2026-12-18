---
id: explorer.4.4
path: explorer
unit: "4.4"
title: Measure, don't guess
level: advanced
minutes: 15
runs_on: local
requires: { tools: none, context: 4K }
summary: One good-looking answer proves little. Score two prompts on the same cases, several times, and let the numbers decide.
layout: notebook
---

## Read
How do you know one prompt is better than another? Most people try each
once and go with a feeling. Instead you'll build a tiny test: six reviews
with known answers, two prompts, a few runs each, and a score.

The right labels: 1 positive, 2 negative, 3 mixed, 4 positive,
5 negative, 6 mixed. Reviews 4 and 5 are traps.

## Predict
Prompt A just says "label each review". Prompt B also says what each label
means. Over three runs each, which scores higher?

- About the same; the model knows what positive means
- [x] Prompt B
- Prompt A, because shorter is clearer

## Try it
Wait for: 3 replies
Prompt: Label each review positive, negative or mixed. 1) Arrived fast, works perfectly. 2) Broke after two days. 3) Great sound, but the battery dies by lunch. 4) Not bad at all, honestly better than I expected. 5) I wanted to love it. 6) Five stars for the design, one star for the app.

This is Prompt A. Run it three times (each run is a fresh chat) and count
how many of the six labels match on each run.

## Try it
Wait for: 3 replies
Prompt: Label each review positive, negative or mixed. Positive: the buyer is happy overall, even if phrased with negatives like "not bad". Negative: unhappy overall, even if it sounds polite. Mixed: clear praise and clear complaint together. Answer as "1: label", one per line, nothing else. 1) Arrived fast, works perfectly. 2) Broke after two days. 3) Great sound, but the battery dies by lunch. 4) Not bad at all, honestly better than I expected. 5) I wanted to love it. 6) Five stars for the design, one star for the app.

This is Prompt B. Run it three times and count again.

## What happened
### If right
B's definitions cover exactly the traps, so it usually scores higher, and
its fixed answer format is easier to check. Did any run of A beat a run of
B? One lucky run is why you measure several.

### If wrong
Compare the totals, not your favorite run. B's definitions cover exactly
the traps, so it usually wins, but runs vary, which is the point: one try
of each can point either way.

## Read
This is an eval: fixed cases with known answers, a score, several runs.
Real ones have dozens of cases and score automatically, but the idea is the
same. They also catch surprises: a new model or a small prompt change can
win on average and break one case you care about.

## Check
A friend says their new prompt is better because it gave a great answer
once. What do you ask?

- Which model they used
- [x] How it scores on the same cases, over several runs, against the old one
- Whether the answer was long

### Why
One answer is a sample of one. A score over fixed cases, run more than
once, is evidence.

## Local vs cloud
Evals run many prompts, so on a cloud model they cost real money; on the
device they're free and you can run them all day. Run the eval on the
model you'll actually use: rankings can flip between models.
