---
id: explorer.4.3
path: explorer
unit: "4.3"
title: Know-how in a folder
level: intermediate
minutes: 10
runs_on: local
requires: { tools: basic, context: 4K }
summary: A skill is instructions the model loads only when it needs them. Add one and watch it load.
---

## Read
Instructions go with every request (3.2), so long ones cost room on every
message. A skill is different: the model sees only its name and a
one-line description, and loads the full instructions when a request needs
them.

## Predict
You add a skill for writing thank-you notes. You then ask the capital of
Peru. Does the model read the skill?

- Yes, it reads every skill on every message
- [x] No, only its one-line description is there
- Only if you name it

## Try it
Open: settings.skills
Wait for: nothing

Copy the text below with the button on its corner, then open Skills. Choose
Import skill, then Paste, paste it, and choose Add and enable. Close Skills
and press Next when it's listed. It lasts as long as this lesson.

```
---
name: thank-you-notes
description: How to write a thank-you note for a gift or a favor.
---
Write exactly three sentences. Name the gift or favor in the first.
Say how you'll use it or what it meant in the second. End with
"Warmly," on its own line, and no name.
```

## Try it
Wait for: a reply
Prompt: What's the capital of Peru?

Ask: What's the capital of Peru?

## Look
This is what the app sent. The instructions name the skill and its one-line
description, and nothing about three sentences or Warmly.

## Try it
Wait for: a reply
Prompt: Write a thank-you note to my aunt for the green scarf she knitted.

Now ask: Write a thank-you note to my aunt for the green scarf she knitted.
Look for a tool line above the answer: the model calling load_skill.

## What happened
### If right
Right. For Peru, only the description sat in the instructions. For the
note, the model decided the skill fit, loaded it, and followed it: three
sentences, ending with Warmly.

### If wrong
It loads only when needed. For Peru, only the description sat in the
instructions. For the note, the model decided the skill fit, loaded it,
and followed it.

## Check
Why keep know-how in skills instead of in the instructions?

- [x] Many skills cost little until one is needed
- Skills make the model smarter
- Instructions can't hold rules

### Why
Ten skills add ten short descriptions to each request; the full text
arrives only when used. That leaves room in the window, which matters most
on small models.

## Local vs cloud
Skills work the same on every model; it's the model that decides when to
load one, and bigger models decide more reliably.
