---
id: switchboard.6.1
path: switchboard
unit: "6.1"
title: Split a job into steps
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 8K }
summary: One long prompt against three short ones, on the same model and the same notes. Which one misses less?
---

## Read
Playbooks are built on one idea: a model does one small job well, and
several jobs at once less well. Here you'll test that on meeting notes,
first with one prompt that asks for everything, then with the same job
split into three messages.

## Predict
A small model gets meeting notes with five promises in them. Which way
finds all five, with the right person and date?

- One prompt that asks for the whole table at once
- [x] Three short messages: find the promises, then who and when, then the table
- Both do the same

## Try it
New chat each time: yes
Wait for: a reply
Prompt: Here are meeting notes. Make a table of every action item with its owner and due date, leave out anything already done, and sort it by date. Notes: Ana will send the venue contract by Friday. The logo is done, thanks Lee. Sam said he can probably look at the budget numbers before Thursday's call. Lee: I'll book the caterer once Ana has the contract. Ana also offered to draft the invitations next week. Priya will check the projector on Monday.
Expect: It makes a table of the action items from the notes.

Send the prompt as it is. Count the rows: the notes hold five promises
that aren't done yet (the logo is).

## Try it
Wait for: a reply
Prompt: Here are meeting notes. List every promise someone made that isn't done yet, one per line, nothing else. Notes: Ana will send the venue contract by Friday. The logo is done, thanks Lee. Sam said he can probably look at the budget numbers before Thursday's call. Lee: I'll book the caterer once Ana has the contract. Ana also offered to draft the invitations next week. Priya will check the projector on Monday.
Expect: It lists five open promises and leaves out the logo.

Now one job at a time, in a fresh chat. First, only the promises.

## Try it
Wait for: a reply
Prompt: For each promise, who made it and by when? If the notes don't say when, write "not said".
Expect: It gives an owner and a date or "not said" for each promise.

Second job: who and when.

## Try it
Wait for: a reply
Prompt: Now make a table of them, sorted by date, with "not said" last.
Expect: It makes a sorted table of the promises.

Last job: the table.

## What happened
Judge: Does the last table list five open promises, including Sam's budget numbers and Priya's projector, and leave out the logo?

### If yes
Three short asks found everything. Each message asked for one thing, so
the model's whole attention went to it. Compare it with the first table:
the one-prompt version is where items go missing, especially the
"probably" ones like Sam's.

### If no
Even split up, this model missed something. That's when a playbook adds
a check: *Does the list include every promise in the notes? If not, go
back, at most twice.* Look at which job went wrong: that's the step a
playbook would split further or check.

## Check
You're turning this into a playbook. Where should "leave out anything
already done" go?

- In the same step that finds the promises
- [x] In a step of its own, or as a field the app can filter on
- In the table step

### Why
Judging "done or not" is a separate job. As a field (`- done: yes or no`)
the app filters on it with `Keep only … where done is no`, the same way
every time, with no model.

## Local vs cloud
Big cloud models get the one-prompt version right more often, so the gap
is smaller there. It's still there on long notes, and steps make a small,
free model on your device good enough for jobs like this.
