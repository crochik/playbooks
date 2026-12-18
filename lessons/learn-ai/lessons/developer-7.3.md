---
id: developer.7.3
path: developer
unit: "7.3"
title: Agents and their limits
level: advanced
minutes: 15
runs_on: local-cloud-optional
summary: An agent is a model in a loop with tools. Errors add up over steps, so give it limits and a person.
layout: notebook
tools: [documents, outbox]
documents: [files/dev/support-inbox.md, files/dev/meeting-notes.md, files/dev/pantry-team.md]
setup:
  instructions: >-
    You are the Pantry team's assistant. Use search_documents and
    read_document to look things up, and send_email to email people. Work
    step by step until the task is done.
    Read every document that bears on the request before you answer, and
    look up addresses in the documents (the team's are in pantry-team.md)
    instead of asking the user. Send only to full email addresses.
---

## Read
An agent is what you've built in this path, run longer: a model that calls
tools, reads the results, and decides the next step on its own, until it
thinks the job is done. `ChatController` already is one, capped at
`maxToolIterations` rounds (8 by default).

## Predict
A task needs four steps in a row, and the model gets each step right nine
times in ten. How often does the whole task come out right?

- Nine times in ten
- [x] About two times in three
- Almost never

## Try it
Wait for: a reply
Prompt: Kofi Asante's email asks whether deletes winning over edits is on purpose. Find what the team decided about conflicts and why, then email Kofi's question and the answer to the person who owns offline editing.

Run Prompt 1. Count the steps in the tool lines: read the inbox, find the
decision, find the owner and their address, send. Check the approval: is it
to `priya@pantry.example`, and does it say "last edit wins, deletes
included"?

## What happened
### If right
Right. 0.9 × 0.9 × 0.9 × 0.9 is about 0.66. Each step's small error rate
compounds, which is why long agent runs fail far more often than single
calls.

### If wrong
About two in three: 0.9 × 0.9 × 0.9 × 0.9 is about 0.66. Each step's small
error rate compounds, which is why long agent runs fail far more often than
single calls.

## Try it
Wait for: a reply
Prompt: Kofi Asante's email asks whether deletes winning over edits is on purpose. Find what the team decided about conflicts and why, then email Kofi's question and the answer to the person who owns offline editing.

Run Prompt 1 again, or on a bigger model if you have one. Did it take the
same path?

## Read
What keeps agents useful:

- A step limit, and a budget of time or money, so a confused run stops.
- Approval on every action that leaves the app, as in 3.2 and 7.2.
- Small, checkable steps, and a final answer that says what it did.
- For long jobs, an agent built for it: `chat_llm_managed_agents` (Claude
  runs the agent in a hosted sandbox), `chat_llm_local_agent` and
  `chat_llm_acp` (coding agents on the user's computer). Their tool calls
  show as cards, and their permission prompts open your approval dialog.

## Check
Your agent sometimes emails the wrong person on step five of seven. What's
the best first fix?

- Raise `maxToolIterations`
- [x] Ask before each send, showing the address, and log each step to find where it goes wrong
- Remove the email tool

### Why
More steps give more chances to go wrong, not fewer. Put a person on the
risky step, and use the log (and an eval) to find the step that fails, then
fix its tool or its instructions.

## Local vs cloud
Small local models lose the thread on long chains; for agents, a cloud model
is strongly recommended, and its runs can cost cents to dollars, since every
step re-sends the growing history. The documents each step reads go to the
provider too.
