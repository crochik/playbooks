---
id: explorer.3.3
path: explorer
unit: "3.3"
title: The window
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: A model reads a limited amount of text at once. Fill it up and see what falls out.
---

## Read
A model can only read so much at once: its context window, counted in
tokens. Apple's built-in model reads about 4,000 (some 3,000 words);
Gemma 4 on this device, 32,000; big cloud models, hundreds of thousands.
Instructions, the whole chat and the reply all share it.

## Predict
A chat grows past the model's window. What happens?

- The model reads faster to keep up
- [x] Part of the chat, usually the oldest, no longer reaches the model
- The app buys a bigger window

## Try it
Prompt: The secret word for today is "marmalade". Just say OK.
Wait for: a reply

Plant a detail early: The secret word for today is "marmalade". Just say
OK.

## Try it
Prompt: Write a 600-word story about a lighthouse keeper.
Wait for: 3 replies

Now fill the chat. Ask for three long things, one at a time, such as: Write
a 600-word story about a lighthouse keeper. Then a story about a train
conductor, then one about a beekeeper.

## Look
Watch the Tokens column: each request is bigger than the last. Compare the
last one with the window above. On a 4,000-token model, the stories alone
push the secret word out; on a 32,000-token one, everything still fits.

## Try it
Prompt: What was the secret word?
Wait for: a reply

Ask: What was the secret word?

## What happened
### If right
Right. When the chat outgrows the window, apps drop or shorten the oldest
part, and the model answers without it. If it still knew "marmalade",
your model's window was big enough. That's the point: the size decides.

### If wrong
The oldest part goes. When the chat outgrows the window, apps drop or
shorten it so the request fits, and the model answers without it. If it
still knew "marmalade", your model's window was simply big enough.

## Check
A chat on a small model has started getting your early details wrong.
What's the best fix?

- Repeat yourself louder, in capitals
- [x] Start a new chat with a short summary of what matters
- Ask the model to try harder

### Why
A fresh chat with a summary puts the important bits back in the window, at
a fraction of the size. Lesson 3.4 does exactly that.

## Local vs cloud
Cloud models have far bigger windows, which is a main reason to use one
for long documents. But you pay for every token in the window on every
request, so a huge chat gets expensive.
