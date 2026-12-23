---
id: explorer.2.2
path: explorer
unit: "2.2"
title: Download a brain
level: intermediate
minutes: 12
runs_on: local
requires: { tools: none, context: 4K }
summary: A downloaded model is a file of numbers. See what its size buys, and what it costs your memory, speed and battery.
---

## Read
A downloaded model is one big file. Its size comes from its parameters,
billions of numbers learned in training, squeezed to a few bits each.
"Gemma 4 E2B" means about 2 billion effective parameters; Gemma 3 1B has 1
billion.

## Predict
A model file has to be loaded into memory to run. A 3 GB model on a phone
with 8 GB of memory: what happens to your other apps?

- Nothing, models run from the disk
- [x] They have less room, and may get closed in the background
- The phone gets faster

## Try it
Open: settings.models
Wait for: nothing

Press the button, choose the free kind that runs on this device, and read
the list. You don't have to download anything: each model shows its
download size, and the list marks which fit this device and which it
recommends. Close it and press Next when you've had a look.

## What happened
### If right
Right. The whole file sits in memory while it runs, so a model is like a
big app that's open. That's why the list hides or warns about models that
barely fit.

### If wrong
The whole file sits in memory while it runs, like a big app that's open.
That's why the list hides or warns about models that barely fit.

## Predict
You give a 1B and a 4B model the same question. What's the trade-off?

- The 4B one is better and faster
- [x] The 4B one answers better but slower, and uses more battery
- They're the same; the number is just a version

## Try it
Wait for: a reply
Prompt: Explain why the sky is blue in two sentences.

If you have a downloaded model, pick it from the chat's ⋯ menu; any model
will do. Ask: Explain why the sky is blue in two sentences. The line under
the reply shows how fast it wrote, in tokens per second.

## Try it
Wait for: nothing

If you have a second model of a different size, start a new chat with the
button at the top, switch to it from the ⋯ menu and ask the same thing.
Compare the speed under the replies, and which answer you'd rather have.
With one model, press Next.

## What happened
### If right
Right. More parameters hold more knowledge and follow instructions better,
but every token takes more work, so a bigger model writes slower and
drains the battery faster.

### If wrong
The number is the model's size. More parameters answer better, but every
token takes more work, so a bigger model writes slower and drains the
battery faster.

## Read
Every model in the list has a model card on Hugging Face, where its makers
say what it was trained for, its window size, its license and its known
weaknesses. Reading one before you download is a good habit.

## Check
You'll be offline for a week with a phone that has 6 GB of memory. Which
model do you download?

- [x] The one the list recommends for this phone
- The biggest one that downloads
- None; models don't work offline

### Why
The recommended one fits with room to spare, so it loads quickly and your
other apps keep running. It works with no network at all.

## Local vs cloud
A downloaded model costs disk space and memory, plus battery while it
works, and nothing per message. A cloud model costs nothing on your device
but charges per message, and needs a network.
