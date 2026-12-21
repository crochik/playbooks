---
id: switchboard.6.2
path: switchboard
unit: "6.2"
title: Write a playbook with AI
level: intermediate
minutes: 12
runs_on: local-cloud-optional
runs_in: app
summary: Describe a job, let the editor's AI chat draft the playbook, then read it, prepare it and run it.
---

## Read
A playbook is plain sentences, so a model can write one. The playbook
editor has a chat of its own for that: it knows the format and every tool
this app has, and it writes straight into the playbook you have open.
You stay the author: you read what it wrote, change what you don't like,
and run it.

## Predict
You ask the chat for "a playbook that turns a recipe into a shopping list".
What do you get?

- A finished playbook that's ready to run
- [x] A draft to read: it may need preparing, and a change or two
- A chat answer you copy by hand

## Try it
Open: playbook.ai
Wait for: nothing

A new playbook opens with the AI chat beside it. The chat writes on your
strongest model (a cloud one, if you have one); Run will test on a model
on this computer. Describe a job you do
every week in a sentence or two, such as "Turn a recipe into a shopping
list grouped by aisle, leaving out what I have at home." Send it, and
watch the draft appear in the source.

## Read
Read the draft before anything else. Look for:

- **Asks for:** at the top: is it what you'd type in?
- One job per `##` step.
- A field list where a step's answer is used later.
- A check that goes back **at most** a few times.
- A **Show me** step at the end.

Ask the chat for changes in plain words: "add a step that leaves out
pantry items", "make the check stricter". Each change lands in the
editor; **Undo** in the chat puts the previous version back.

## Try it
Wait for: nothing

Press **Prepare**, then **Run**: the Run tab's **Test on** shows the
model it runs on. Save it when you like it (Cmd or Ctrl +
S). It's yours now: in your library, in the palette as *Run …*, and a
tool your chats can call.

## Check
The chat wrote a step "Find my unread mail from this week". What makes it
dependable on every device?

- Leave it: the model will work it out
- [x] Ask the chat to write it as `Use Mail › search with …`
- Add "please" to the sentence

### Why
A sentence is read once, when the playbook is prepared, and a different
device may read it differently. The exact `Use Source › tool` form means
one thing everywhere, and the editor checks it against the app's tools.

## Local vs cloud
Drafting a playbook is the one place a strong model pays off most: it
writes the steps that a small model then runs, for free, every time. The
chat uses the model you pick in it; a cloud model sends your description
and the draft to its provider.
