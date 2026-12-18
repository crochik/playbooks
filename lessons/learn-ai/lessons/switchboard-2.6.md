---
id: switchboard.2.6
path: switchboard
unit: "2.6"
title: Make pictures and audio
level: intermediate
minutes: 8
runs_on: local-cloud-optional
runs_in: app
summary: Hear answers read aloud on this device, and see what drawing pictures needs and costs.
---

## Read
Most chat models only write text. Switchboard adds two kinds of output on
top: reading answers aloud, and pictures from models that can draw.

Reading aloud can use the voice built into your device, which is free and
private, or a cloud voice that sounds more natural.

## Predict
Can the model you downloaded draw a picture?

- Yes, any model can make images
- [x] No, drawing needs a model made for images, today a cloud one here
- Only if you ask politely

## Try it
Wait for: a reply

Ask the model a short question, then press the speaker at the top of the
chat to hear the latest reply read aloud.

## Read
To make pictures, add an OpenAI model with your key (lesson 1.4), then in
Edit connection, under Advanced, set Draw pictures to On. The model can
then make and edit images when you ask, and they appear in the chat.

## Try it
If you have an OpenAI model with Draw pictures on, ask it for a simple
picture, such as "a postcard of a lighthouse at dawn". If not, read on:
Next is on.

## What happened
### If right
Right. Text models write words; pictures come from a separate image model
the chat model calls. On this device, Switchboard reads aloud but doesn't
draw.

### If wrong
A text model can't draw on its own. Pictures come from an image model the
chat model calls, today OpenAI's here. Reading aloud, though, works on
this device.

## Local vs cloud
The device's voice reads answers for free and offline. A picture from a
cloud image model costs a few cents each, more for large or detailed ones,
and your prompt goes to the provider.
