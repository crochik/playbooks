---
id: switchboard.5.4
path: switchboard
unit: "5.4"
title: Big models and your memory
level: advanced
minutes: 9
runs_on: local
runs_in: app
summary: What decides whether a model fits, and why a longer window needs more memory too.
---

## Read
A model has to sit in memory while it runs. Its size comes from two
things: how many parameters it has, and how many bits each is stored in.
"Q4" means about 4 bits each, so an 8 billion parameter model in Q4 is
about 5 GB.

Then the window takes more: the model keeps notes on every token in the
chat, and that grows with the window.

## Predict
A 5 GB model file. How much memory does it need to run with a 32K window?

- 5 GB, the size of the file
- [x] More than 5 GB, because the window needs memory too
- Less, because only part of it loads

## Try it
Open: settings.models

Look at the downloaded models the list offers: each shows its size, and
the large ones warn when this device is short of memory. Open Edit
connection on a downloaded model and find its window under Advanced.

## What happened
### If right
Right. The file loads whole, and the window adds memory on top. That's why
Switchboard checks free memory before a big model loads, and picks a
smaller window when it's tight.

### If wrong
It needs more than its file: the window adds memory on top. That's why
Switchboard checks free memory before a big model loads, and picks a
smaller window when it's tight.

## Check
A model barely fits, and answers crawl. What helps first?

- A bigger window
- [x] A smaller window, or a smaller quantization of the same model
- Closing the chat and asking again

### Why
Both cut memory. A smaller window means shorter chats; Q3 or Q2 means
slightly worse answers. A model that swaps to disk is slower than a
smaller one that fits.

## Read
Some big models are a mixture of experts: they hold many parameters but
use only a few billion per token, so they answer like a small model in
speed while needing the memory of a big one.

## Local vs cloud
On your computer, a bigger model costs memory and speed, not money. In
the cloud the provider holds the memory; you pay per token instead, and
the biggest models are only there.
