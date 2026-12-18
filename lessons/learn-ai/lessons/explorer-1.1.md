---
id: explorer.1.1
path: explorer
unit: "1.1"
title: First contact
level: beginner
minutes: 5
runs_on: local
# No tools, so the device's built-in model can run it too.
requires: { tools: none, context: 4K }
summary: Chat with a model that lives on this device, even with the internet off.
---

## Read
Hi, I'm your guide. I'll sit beside the chat, set up small experiments and
point at what to look at. The model in the chat is the thing we're
studying; it never sees what I say to you.

The chip at the top says which model this lesson uses. If it says on
device, it runs right here. (If it says cloud, you have no model on this
device yet; keep the internet on and read along.)

## Predict
Turn off Wi-Fi (and mobile data on a phone) before you go on. With no
internet at all, will the model still answer?

- No, AI needs the internet
- [x] Yes, it's on this device
- Only short answers

## Try it
Prompt: Suggest a dinner I can make with eggs, spinach and rice.
Wait for: a reply

With the internet off, ask it anything: a recipe idea, a word you can't
remember, a two-line poem.

## What happened
### If right
Right. The whole model is a file on this device, and the app runs it
here. Nothing you typed went anywhere.

### If wrong
It answered. The whole model is a file on this device, and the app runs it
here, so it needs no network and nothing you typed went anywhere.

## Try it
Prompt: What were the biggest news stories this week?
Wait for: a reply

Now ask it something that happened this week.

## Read
It can't know: it learned from text collected up to a date, and it has no
way to look anything up. It may say so, or it may make something up, which
is lesson 1.4. Turn Wi-Fi back on when you like.

## Check
Where does a model on your device get its answers?

- [x] From what it learned before it was downloaded
- From a quick web search
- From other people's chats

### Why
A model is a frozen snapshot of patterns in text. Unless the app gives it a
tool to search, everything it says comes from that snapshot and from what's
in the chat.

## Local vs cloud
A cloud model works the same way, but runs on the provider's computers: it
needs the internet, knows more, and your words travel to the provider. Some
cloud apps add web search as a tool, which is how they know this week's
news.
