---
id: developer.5.1
path: developer
unit: "5.1"
title: A label from a chat model
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: Ask a chat model to label text with a confidence, and see what that number is really worth.
layout: notebook
---

## Read
Many app features need a decision, not a reply: is this review angry, is
this message asking for a refund, which team should get this ticket. A chat
model can answer, and you can even ask it how sure it is.

## Predict
You ask a chat model for a label and a confidence from 0 to 100, three times
on the same text. What do the confidences look like?

- [x] Round, similar numbers like 90 or 95, whether it's right or not
- Precise numbers that match how often it's right
- Very different each time

## Try it
Wait for: a reply
Prompt: Label the tone of this message as calm, annoyed or angry, and give your confidence from 0 to 100. Reply as: tone, confidence. Message: "Third time asking. Where is my refund? I'm not waiting another week."

Run Prompt 1 three times. Note the label and the number each time.

## What happened
### If right
Right. A chat model writes the confidence as words, the way a person might,
so it lands on round, comfortable numbers. Nothing ties 90 to being right
nine times in ten.

### If wrong
The numbers come out round and similar, like 90 or 95. The model writes the
confidence as words, so nothing ties 90 to being right nine times in ten.

## Try it
Wait for: a reply
Prompt: Label the tone of this message as calm, annoyed or angry, and give your confidence from 0 to 100. Reply as: tone, confidence. Message: "Hi, the delivery came a day late, no big deal, but the eggs were cracked."

Run Prompt 2 a few times. This one sits between calm and annoyed. Does the
confidence drop the way it should when the answer is unclear?

## Read
And the cost: every label is generated text, so each answer pays for output
tokens, and the model writes them one at a time. Over 10,000 messages that's
real time on a phone and real money on a cloud model. chat_llm can still use
a chat model for decisions:

```dart
final decide = decisionServiceFor(chatConnection, chatServices: myFactory)!;
final result = await decide.decide(request);
result.calibrated;   // false: the percentages are the model's guess
```

## Check
You want to send messages a chat model labels "angry" with confidence over
80 to a person. What's the risk?

- None: 80 is a high bar
- [x] The 80 isn't measured, so the cut-off doesn't mean what it says
- The model will refuse to label anger

### Why
A threshold only works if the number behind it is calibrated: of all answers
at 80%, about 80% are right. Self-reported confidence usually isn't. The next
lesson shows a model built to give that number.

## Local vs cloud
Big cloud models label more accurately, but their stated confidence is still
a guess, and each label costs output tokens. On the device it's free but
slower per label.
