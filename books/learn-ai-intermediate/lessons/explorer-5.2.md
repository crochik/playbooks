---
id: explorer.5.2
path: explorer
unit: "5.2"
title: Making pictures
level: intermediate
minutes: 8
runs_on: cloud-required
requires: { tools: none, context: 4K }
summary: Image models paint from words. Change one word and see how much the picture moves, and what each one costs.
---

## Read
Making pictures needs a cloud model today: image models are too big and
slow for most phones and laptops. So this is the one lesson that costs
money, usually a few cents per image, more for large or high-quality ones.
If you'd rather not pay, read along: you can finish without making any.

## Predict
You generate "a red bicycle leaning on a blue door", then change only
"red" to "green". What comes back?

- The same picture with a green bike
- [x] A new picture: different bike, door and light, now with a green bike
- An error, it already made that one

## Try it
Open: settings.models
Wait for: nothing

You need a cloud model that makes images, such as a Gemini one with
"image" in its name. If you don't have one, the button adds one with your
own key from Google. To read along instead, press Next.

## Try it
Wait for: nothing

Pick the image model from the chat's ⋯ menu and ask for: a red bicycle
leaning on a blue door, morning light. Then ask again with green instead
of red. Press Next when you've seen both, or to skip.

## What happened
### If right
Right. Each picture starts from random noise and is refined toward your
words, so a new request is a new picture. Some models can edit the last
image instead; that's how you keep the rest the same.

### If wrong
Each picture starts from random noise refined toward your words, so a new
request makes a new picture, not a recolored one. Some models can edit the
last image instead.

## Check
Image models often fumble one kind of detail. Which?

- Colors
- [x] Exact text, like a sign that should read OPEN
- Lighting

### Why
They paint shapes that look like letters. Newer models spell much better,
but check any text before you use a picture.

## Local vs cloud
No practical image model runs on a phone yet, so pictures are cloud-only
here and every one is billed. The prompt goes to the provider, and so does
any photo you ask it to edit. Check the provider's rules before using
pictures commercially.
