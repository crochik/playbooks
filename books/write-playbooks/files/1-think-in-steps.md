# 1. Think in steps

**The goal of this chapter:** see why a job written as small steps gets
better results than the same job in one prompt, so you know what to aim
for before you write a line.

## What goes wrong with one long prompt

Say you paste meeting notes and ask: *"List the action items with an
owner and a due date, leave out anything already done, sort them by date
and make a table."* A good model gets it right most days. On a bad day it
skips an item, invents an owner, or sorts by name. A small model on your
device does that more often. Three things are going on:

- **Too many jobs at once.** Finding, judging, filtering, sorting and
  formatting are five jobs. A model does each one a little worse when it
  is doing the other four too.
- **Everything is in view all the time.** The longer the request, the
  more there is to lose track of. Small models have small windows; even
  big ones attend less to the middle of a long request.
- **Nobody checks.** The answer comes back, you skim it, and the missing
  item stays missing.

## What a playbook does instead

A playbook splits the job and gives each part to whoever does it best:

| Part of the job | Who does it |
| --- | --- |
| Asking you for the notes and the date | The app, as a form |
| Finding each promise in the notes | A model, one short request |
| Turning "Friday" into a date | A model, one item at a time |
| Leaving out what's done | The app, by a rule |
| Sorting and the table | The app |
| Is anything missing? | A model, answering yes or no |

Every model call is short and about one thing, so a small model does
work that otherwise needs a big one. Everything that isn't writing or
judging is done by the app, the same way every time.

## Three habits

**One job per step.** If you can't name a step in two or three words
(*Find items*, *Check dates*, *Show*), it is doing too much. Split it.

**Name what each step gives back.** A step that ends with a short list of
fields (`- owner: who promised it`) gets back named values, not prose. The
next step can loop over them, filter them or show them as a table, and
you can read exactly what was asked for.

**Say what good looks like, and check it.** A check is a yes-or-no
question about the work so far: *Does every item have an owner?* If not,
the playbook goes back, at most a set number of times. A check is cheap,
and it catches the mistakes that matter before you see them.

## What stays the same, and what doesn't

The words of a playbook are a program. The app decides how each step runs
once, when the playbook is **prepared**, and saves that reading. After
that the shape of a run never changes: the same steps, in the same order,
with the same checks. What changes is only what a model writes inside a
step. That is why a playbook can be shared: someone else can read it and
know what it will do before they press Run.

## When not to write a playbook

- A one-off question: just ask in a chat.
- A job that is mostly arithmetic or exact data handling: that belongs
  in an app tool, which a playbook can call (chapter 5).
- A conversation that goes wherever it goes: a chat with good
  instructions (a project) fits better.

## Try it

Pick a job you've asked a model to do more than twice. Write its parts
down the left side of a page, as in the table above, and next to each
one, who should do it: you, the app, or a model. That list is the outline
of your first playbook.

Next: [Your first playbook](2-first-playbook.md).
