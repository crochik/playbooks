---
id: explorer.5.1
path: explorer
unit: "5.1"
title: Seeing
level: beginner
minutes: 8
runs_on: local-cloud-optional
runs_in: app
summary: Show a model a photo. It gets the gist, then stumbles on the small print.
---

## Read
This lesson runs in Switchboard itself; I'll stay beside the app.

Some models read images: Gemma 4 on the device, and most cloud models. The
app shrinks the photo and cuts it into patches, which become tokens like
words do.

## Predict
You send a photo of a busy desk and ask about the tiny print on a sticky
note in the corner. What happens?

- It reads it perfectly; it sees what you see
- [x] It describes the desk well but misreads or invents the small print
- It can't see photos at all

## Try it
Wait for: a file is sent

In a chat on a model that reads images, use Attach to send a photo of a
busy scene (a shelf, a desk, a fridge door) and ask: Describe this photo.
If Attach doesn't show, the chat's model can't read images: pick another
from the chat's model menu.

## Try it
Wait for: a reply

Now ask about a small detail: some small text, a label, how many of
something there are. Check it against the photo yourself.

## What happened
### If right
Right. The photo was shrunk to fit, so fine detail was blurred before the
model saw it, and it filled the gap with a likely guess, like 1.4's
made-up book.

### If wrong
The gist is easy; the fine print isn't. The photo was shrunk to fit, so
small detail was blurred before the model saw it, and it filled the gap
with a likely guess.

## Check
You want the total from a long receipt. What helps most?

- Ask it to look harder
- [x] Crop the photo to the receipt, or send a close-up
- Send the photo twice

### Why
A crop spends the model's limited pixels on what matters. Close-ups beat
wide shots.

## Local vs cloud
Gemma 4 on the device reads photos for free and the photo stays here, but
misses more detail. Cloud models read fine print far better; the photo
goes to the provider, and images cost more tokens than text.
