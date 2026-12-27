# Write your own playbooks

## Why write one

You already know how to get a good answer out of a model: you write a
careful prompt, read the answer, and ask again when it slips. A playbook
keeps that care. It is the job written down as steps, in plain sentences,
so it runs the same way next week, on a small model, for someone who has
never seen your prompt.

Two ideas carry everything in this book:

- **A model does one small thing well.** Asked for one thing with only
  what it needs, even a free model on your device is dependable. Asked for
  five things at once, any model starts to skip and invent. So a playbook
  is a list of small steps, each with its own short request.
- **What can be checked, should be.** The app can count, compare and
  loop without a model. A model can judge yes or no. A playbook says what
  a good result looks like, and goes back when it doesn't get one.

A **lesson** turns the same format around: instead of doing a job, it
teaches an idea. The learner predicts what a model will do, tries it, and
the guide explains the gap. If you know something about AI that people
get wrong, a lesson is how you show them.

## How to read this book

Read the chapters in order the first time; each builds on the one before.
Keep Switchboard open beside it. Each chapter ends with **Try it**, a small
change to make in the editor.

1. [Think in steps](files/1-think-in-steps.md): the theory. Why small
   steps, fresh context and named answers beat one long prompt.
2. [Your first playbook](files/2-first-playbook.md): from a job you do to
   a playbook that runs, line by line.
3. [Every kind of step](files/3-every-kind-of-step.md): asking, writing,
   answers with fields, loops, copying, filters, sorting, conditions,
   results. The
   reference you'll come back to.
4. [Checks that catch mistakes](files/4-checks.md): how to say what good
   looks like, how to retry without looping forever, and the `Done when:`
   list every run is held against.
5. [Tools and what a playbook needs](files/5-tools-and-needs.md): calling
   the app's tools and MCP servers, files and drives, notes, and what
   keeps a run safe.
6. [Prepare, test and fix](files/6-prepare-test-fix.md): readings and the
   lock, the problems list, testing on a small model, common mistakes.
7. [Write a lesson](files/7-write-a-lesson.md): the teaching loop, every
   teaching step, judging what happened, notebooks and app lessons.
8. [Books, sharing, and writing with AI](files/8-books-and-ai.md): covers,
   indexes and links; contributing; and drafting with the AI chat in the
   editor.

## The worked examples

Each one is used in a chapter and runs as it is. Open one, press **Copy to
edit**, and change the copy.

- [Thank-you note](playbooks/thank-you-note.md): three steps. Asks for
  input, writes, shows. Chapter 2.
- [Recipe to shopping list](playbooks/shopping-list.md): answers with
  fields, a loop, a filter and a table. Chapter 3.
- [Headline writer](playbooks/headline-writer.md): a check that sends the
  model back, at most twice. Chapter 4.
- [Review a playbook](playbooks/review-a-playbook.md): paste a playbook
  and it reviews each step against the rules in this book. Use it on your
  own. Chapter 6.

## The lesson

One lesson teaches the core idea by doing it. Take it in Learn, and read
its text (open it here) as a worked example of the lesson format for
chapter 7.

- [Split a job into steps](lessons/switchboard-6.1.md): one long prompt
  against three small ones, on the same model.

To practise drafting with the editor's AI chat, take *Write a playbook with
AI* in Get to know Switchboard 2, the book that comes with Switchboard.

## What you'll need

Switchboard on a computer, and any model. A strong model (a cloud one, or
the biggest your computer runs) helps when you press **Prepare**: it reads
each step once, and every later run follows that reading, even on a small
model. The exact rules the app checks are in the repository's FORMAT.md;
this book is the why and the how.
