# 6. Prepare, test and fix

**The goal of this chapter:** get a playbook from "it ran once" to "it
runs every time, on a small model", and know what to do when it doesn't.

## What Prepare does

A step written in the app's own words (*For each*, *Show me*, *Use
Files › list*…) means one thing, always. A step written as a sentence
could be writing or a tool call: *Summarize the notes* is writing, *Find
my unread mail* is a call to Mail. **Prepare** asks a model to read each
such step once and decide. The Steps tab shows each reading:

- **Model writes**: a model will write this step's text.
- **Tool**: the step will call that tool, with those inputs.

The readings are saved in a `.lock` file beside the playbook. Every run
follows the lock, so the shape of a run never depends on the model
running it. That's why it pays to prepare with the strongest model you
have: a good reading once makes every later run on a small model better.

Editing a step's text makes its reading stale; the status line shows how
many steps need reading again. In the Steps tab each step has **Read
again** (or **Read with model**), and **The model writes this**, which
pins a step as writing with no model at all. Pin a step whenever you know
it's writing: it's instant and can't be misread.

## The problems list

The Steps tab lists problems with their line; tap one to jump to it.

- **Errors** stop a run: a step not read yet, a `For each` over something
  that isn't a list, a tool the app doesn't have, a required tool input
  missing, two steps with the same name, a `go to` a step that doesn't
  exist.
- **Warnings** don't, but read them: a bold **name** nothing sets (often
  a typo, or the singular/plural slip: **item** vs **items**), going back
  with no "at most", "If yes" after a step that asked nothing.

## Testing a playbook

1. **Run it with real input**, not the example you wrote it for. The
   messy meeting notes, the recipe with a missing amount.
2. **Run it on the smallest model you'd expect it to meet.** If it works
   on a free model on a phone, it works everywhere. When it fails, the
   failing step is almost always doing too much: split it.
3. **Open the run's steps.** Each one shows exactly what its model was
   sent and what came back. When a result is wrong, find the first step
   whose output is wrong. That step's text is what to fix.
4. **Run it three times.** Writing differs each run; the shape shouldn't.
   If a check sends it back every time, the step before it asks for
   something the model can't reliably do.

## Common mistakes, and the fix

| You see | Usually | Fix |
| --- | --- | --- |
| A value shows as `**notes**` in a result | The name isn't set by any earlier step or input | Check the spelling; a step's result is named after the step |
| "not a list" in For each | The step before answered prose | End it with a field list: `- items: a list of …` |
| An item is skipped | One step finds *and* judges *and* formats | Split finding from judging |
| Made-up details | The step asked for something not in its input | Say where the answer comes from: "from the **notes**" |
| The check always fails | The question asks for more than the step asked for | Make the step and its check ask for the same thing |
| A tool step reads as writing | A sentence that's vague about the tool | Write `Use Source › tool` |
| It loops three times and gives up | No cap, or a cap too high for a hard step | Make the step easier; keep the cap at twice |

## Review a playbook

[Review a playbook](../playbooks/review-a-playbook.md) in this book reads
a playbook you paste and reviews each step against these habits: one job
per step, a named result, a capped way back, a result at the end. Run it
on your draft before you share it. It's also a worked example of a
playbook that reads text and judges it with fields.

## Try it

Take a playbook of your own, or a copy of
[Recipe to shopping list](../playbooks/shopping-list.md), and break it:
rename the step *Sort* to *Aisles*. Read the problems the Steps tab shows,
then fix them. Then run Review a playbook on it.

Next: [Write a lesson](7-write-a-lesson.md).
