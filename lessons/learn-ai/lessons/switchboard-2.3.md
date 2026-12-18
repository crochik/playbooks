---
id: switchboard.2.3
path: switchboard
unit: "2.3"
title: Skills
level: intermediate
minutes: 9
runs_on: local
runs_in: app
summary: Teach the model a way of working once, as a skill it loads only when a task needs it.
---

## Read
A skill is a markdown file, SKILL.md, with a name, a one-line description
of when to use it, and instructions. The model sees only the names and
descriptions until a task fits one; then it loads that skill's full text.

That's the difference from a project's instructions, which go with every
message whether they're needed or not.

## Predict
You add ten skills. How much of your model's window do they take on a
message that needs none of them?

- All ten skills' full text
- [x] Just their names and one-line descriptions
- Nothing at all

## Try it
Open: settings.skills

On the Skills page, choose Import skill, then Paste, and paste this:

```
---
name: meeting-notes
description: Use when the user asks to turn rough notes into meeting minutes.
---
Write minutes with three headings: Decisions, Action items (owner and
date), Open questions. Keep each item to one line. Never invent owners.
```

## Try it
Open: chat.new
Wait for: a reply

Paste some rough notes and ask: "Turn these into meeting minutes." For
example: "talked pricing, Sam thinks 10% too much, Ana to check competitor
prices by Friday, still unsure about launch date".

## What happened
### If right
Right. Only the description was there to begin with. Your request matched
it, so the model loaded the skill, and the minutes follow its three
headings.

### If wrong
The model sees only each skill's name and description until a task needs
one. Your request matched this one, so it loaded the full text, and the
minutes follow its headings.

## Check
A skill keeps being ignored. What do you change first?

- Make the instructions longer
- [x] Make the description say plainly when to use it
- Add more skills

### Why
The description is all the model reads when it decides. If it doesn't
name the kind of request, the skill never gets loaded.

## Local vs cloud
Skills work the same on every model. Small models on the device pick a
skill less reliably, so a clear description matters more there. Loading a
skill adds its text to the chat, which a cloud model bills as input.
