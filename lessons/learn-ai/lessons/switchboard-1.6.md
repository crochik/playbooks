---
id: switchboard.1.6
path: switchboard
unit: "1.6"
title: Dictate, listen and talk
level: beginner
minutes: 7
runs_on: local-cloud-optional
runs_in: app
summary: Speak instead of typing, hear replies read aloud, and hold a spoken back-and-forth in talk mode.
---

## Read
Switchboard can turn speech into text, and text back into speech. Each
part has its own choice of engine:

- **Dictation** turns what you say into text in the message box. It's a
  job on the AI providers page; This device uses your system's own
  recognizer, free and offline for the languages it has.
- **Read aloud** speaks a reply in your device's voice.
- **Talk mode** puts both together: you speak, the model answers out loud.

## Predict
You dictate a question to a model on this device. Does the model hear
your voice?

- Yes, it listens to the recording
- [x] No, it gets the text the recognizer wrote
- Only cloud models hear voices

## Try it
Wait for: a reply

Press the microphone in the message box, say a short question, check the
text it wrote, and send it.

## What happened
### If right
Right. The recognizer turns your voice into text first, and the model
reads that text like anything you typed. A misheard word reaches the
model as written, so glance at it before you send.

### If wrong
The model never hears you. The recognizer writes your words as text, and
the model reads that like anything you typed, misheard words included.

## Try it
Open: talk.start

A talk bar opens over the app. Ask a question out loud and listen to the answer; tap
the mic to ask another, or hang up to go back to the chat.

## Check
In talk mode on a model on this device, what leaves your device?

- [x] Nothing, if dictation and the voice are on this device too
- Your recording, always
- The model's reply, to be read aloud

### Why
Each step runs where its engine runs. With the device's recognizer, its
voice and a model on the device, the whole conversation stays here.

## Local vs cloud
The device's recognizer and voice are free and private, but a bit
robotic and limited to the languages your system has. On OpenAI or
Gemini, Live voice in talk mode (in Edit connection) talks with the model
directly, faster and more natural, billed per minute of audio.
