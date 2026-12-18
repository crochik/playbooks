---
id: explorer.5.3
path: explorer
unit: "5.3"
title: Hearing you
level: beginner
minutes: 6
runs_on: local
runs_in: app
summary: "Dictate a message. The model never hears you: something else turns your voice into text first."
---

## Read
This lesson runs in Switchboard itself; I'll stay beside the app.

The chat's composer has a mic button, Dictate. Whatever you say becomes
text in the box, which you can fix before sending.

## Predict
When you dictate, what does the chat model get?

- A recording of your voice
- [x] Text, already transcribed
- Both, to be sure

## Try it
Wait for: a reply

Press Dictate and say a sentence with names and numbers in it, like: Book a
table for six at Ottavio's on the twenty-third at seven thirty. Check what
it wrote before you send.

## What happened
### If right
Right. A speech recognizer, usually your device's own, turns your voice
into text, and only that text goes to the model. Names and numbers are
where it slips most.

### If wrong
The model gets text. A speech recognizer, usually your device's own, turns
your voice into text first, and only that goes to the model. Names and
numbers are where it slips most.

## Read
Where does your voice go? It depends on the device: many phones and
computers recognize speech on the device, but some send audio to the
system's servers for some languages. Your system's privacy or dictation
settings say which. Switchboard can also send dictation to a cloud model,
which handles noise and accents better.

## Check
Dictation keeps mishearing a colleague's name. What fixes it?

- Ask the chat model to listen harder
- [x] Fix the text in the box before you send
- Speak louder

### Why
You see the transcript before the model does. Correct it there and the
model gets it right.

## Local vs cloud
On-device dictation is free and private but struggles with noise, accents
and rare names. Cloud transcription is more accurate and costs a little
per minute; the audio goes to the provider.
