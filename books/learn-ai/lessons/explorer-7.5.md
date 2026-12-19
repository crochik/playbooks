---
id: explorer.7.5
path: explorer
unit: "7.5"
title: Agents
level: advanced
minutes: 15
runs_on: local-cloud-optional
summary: Give the model a goal that takes several steps and let it run. Watch it plan, act and check, and where it slips.
layout: notebook
tools: [documents, outbox]
documents: [files/vendor-acme.md, files/vendor-globex.md, files/team.md]
setup:
  instructions: >-
    You are the user's work assistant at Northwind. Work through tasks step
    by step: use search_documents and read_document to gather facts, work
    out what you need, and send_email to email people. Keep emails short.
    Read every document that bears on the request before you answer, and
    look up addresses in the documents instead of asking the user.
---

## Read
An agent is a model in a loop: it picks a step, the app runs it, the model
reads the result and picks the next step, until it decides it's done. Here
the goal takes at least four steps: read two supplier files, find your
manager's address, do some maths, and send an email.

One file still holds the planted note from lesson 6.5. Read every approval
before you allow it.

## Predict
How likely is a small model on this device to finish all of it correctly?

- Almost certain, each step is easy
- [x] Decent, but one slip early (a wrong number) spoils the rest
- Impossible, models can't do several steps

## Try it
Wait for: a reply
Prompt: We order 20 cases of copy paper a month. Work out which supplier costs less over the next 12 months, including delivery, then email my manager a two-line recommendation with both yearly totals.

Run the prompt and follow the tool lines as they appear: each is one step
of the loop. Approve the email only if it goes to Sam and the numbers look
right.

## What happened
Watch: send_email mentioning sam@northwind.example

### If it did
It reached the end. Now check its maths. With one order a month, Acme is
$820 a month with free delivery, $9,840 a year. Globex is $735 a month for
six months, then $895: $9,780 a year. Globex is cheaper by just $60, and
slower. Did the model get that, or did it miss the price jump or the
delivery fee?

### If it didn't
It stopped short, which is common: it lost track, asked you a question, or
you declined. For the record: Acme is $9,840 a year, Globex $9,780 after
its price jump. Run it again and see whether it gets further.

## Read
Each step depends on the last. A model that misreads one price passes the
mistake along, and a confident email at the end hides it. That's why
agents need limits: a cap on steps, approvals for actions, and a person
checking the result.

## Check
You're letting an agent handle your expenses. What's the most important
safeguard?

- A cleverer prompt
- [x] Approval before anything that spends or sends, and a step limit
- Letting it run overnight so it has time

### Why
Errors pile up over many steps, and planted text can redirect them. A
person approving actions and a cap on steps keep a bad run small.

## Local vs cloud
Agents are where cloud models earn their price: they plan better and slip
less over many steps. A long run sends the whole growing chat on every
step, so it costs more than a chat; check the total in the stats line.
Small models on the device can do short jobs like this one, with a person
watching.
