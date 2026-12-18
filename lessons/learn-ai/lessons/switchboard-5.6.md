---
id: switchboard.5.6
path: switchboard
unit: "5.6"
title: Agents
level: advanced
minutes: 10
runs_on: cloud-required
runs_in: app
summary: An agent works through many steps on its own. See where it runs, what it can touch and what it costs.
---

## Read
In a normal chat, the model answers and waits for you. An agent keeps
going: it plans, runs tools, reads the results and tries again until the
task is done. On a desktop, Switchboard can connect to three kinds:

- **Claude agent**: runs in Anthropic's cloud, with your own key
- **Claude Agent (local CLI)**: the claude command-line tool you've
  installed, working in a folder on this computer
- **ACP agent**: another coding agent that speaks the Agent Client
  Protocol, such as Codex, Gemini CLI or goose

## Predict
You give a local agent a folder and a task. What can it change?

- Nothing without asking for each step
- [x] Files in that folder, within the permissions you give it
- Anything on your computer

## Try it
Open: settings.models

On the AI providers page, choose Add a model and look at the agents it
offers. If you
already use one of these agents and have its key or tool set up, add it;
if not, read on.

## Try it
If you added one, start a chat on it with a small, safe task, such as
"List the files in this folder and summarize the README". Watch the tool
lines as it works.

## What happened
### If right
Right. An agent works where it runs: a local one in the folder you
gave it, a cloud one in its own environment. Its permissions decide
which steps ask you first.

### If wrong
An agent acts in the place you give it: a local one in that folder, a
cloud one in its own environment. Its permissions decide which steps ask
first; it can't reach the rest of your computer.

## Check
Why can an agent cost far more than a chat for the same request?

- Agents use a more expensive price list
- [x] Each step is another model call that reads everything so far
- They always use the biggest model

### Why
Ten tool steps are ten model calls, and each one reads the task plus all
earlier results. Set a budget where the agent offers one.

## Local vs cloud
Agents need a strong model, so today they run on cloud models, billed per
token to your key. A local CLI agent keeps the files on your computer, but
what it reads is still sent to its model's provider.
