# 5. Tools and what a playbook needs

**The goal of this chapter:** have a playbook do things in the world
(search mail, read files, keep notes, call another playbook) and say
plainly what it needs, while the person stays in charge.

## Tools come from the app

A playbook can't do anything the app can't. What it *can* do comes from
the app's **tool sources**: its own (Files, Notes, Playbooks, your
chats…) and each MCP server you've connected (a mail server, a calendar,
a database). Each source has tools: `Files` has `list`, `read` and
`write`; `Notes` has `read`, `add` and `list`.

## Calling a tool

Write the source, the tool and its inputs:

```markdown
## Find the emails
Use Files › list
- path: **inbox**
- glob: *.eml
- format: paths
Call them **emails**.
```

or on one line:

```markdown
Use Notes › read with name: **person**.
```

This `Use Source › tool` form is exact: it needs no model to read it, the
Steps tab shows it as a tool call, and a mistake (a tool that doesn't
exist, an input it doesn't take, a required one missing) shows as a
problem with its line. Use `›` or `>` between source and tool.

**Where to find the exact names:** ask the AI chat in the editor (chapter
8), which knows every tool this app has in this form, or look at the
source's tools in Switchboard's tool settings.

You can also describe a tool call in a sentence (*Find my unread mail from
this week*). When the playbook is prepared, a model reads that sentence
once and picks a tool and inputs; the Steps tab shows what it chose, and
you can pin it. That's handy for a first draft. Write the exact form when
you can: it reads the same on every device.

## For each, with a tool

Loops work with tools too. Inside the loop, the item's fields go by their
own names, so each call can use them:

```markdown
## Save
For each of the **replies**, use Files › write
- path: /chat/replies/re-**file**
- content: **eml**
- mode: overwrite
```

That's from Email triage in the Everyday book, which is worth reading
whole: it lists files, reads each one, answers with fields, writes a
reply per email and shows a table.

## Needs: say what it needs

```markdown
Needs: a model, Files, Mail.
```

`Needs:` goes under the description. It tells the person, before they
run it, what it will use, and the app can set up what's missing. The
words the app knows: *a model*, *a model that sees images*, *a model
that hears*, *a long-context model*, *files*, *a folder*, *notes*, *your
chats*, *voice*, *web search*. Any other word is a service: the name of a
tool source, usually an MCP server (`Mail`, `Calendar`, `Linear`).

A playbook that names a service in `Needs:` has its tool steps read on
each device, against the tools that device has: your *Mail* and someone
else's may be different servers with different tool names.

`Set up Calendar.` as a step sets up what it names, if it isn't already,
with the step's text as the explanation. Use it in guided playbooks for
people new to the app.

## The model it runs on

*A model* in `Needs:` takes any model. When a playbook needs more of its
model, say so in front matter at the top of the file, the same way
lessons do:

```markdown
---
model:
  requires: { tools: basic, context: 8K }
  suggest: [Gemma 4 E2B]
  cloud: optional
---
# Find the emails
```

- `tools`: `none` (default), `basic` (calls a tool when told which) or
  `good` (picks among many and chains them).
- `context`: the window it needs, `4K` to `128K`. Long inputs (a whole
  email thread, a long recipe) need more.
- `thinking: true` and `vision: true` when a step needs a model that
  reasons first, or reads pictures.
- `suggest:` models to offer when the person has none that fits, best
  first. `cloud: recommended` says a cloud model does it better.
- `only: <model>` pins one model, like `Needs: only <model>`. Use it only
  when the readings were checked on that one model.

It is a floor: a stronger model is always fine. Aim it low. The point of
a playbook is that a small model on the person's own device can follow
it, so ask for what the steps really need, and if a step only works on a
big model, split it (chapter 6) before you raise the floor. When the
person's model falls short, the app offers one that fits instead of
starting a run that will stumble.

## Files and drives

- `Files › list`, `read` and `write` work on **drives**: folders the
  person picked, and `/chat`, the run's own scratch space.
- An input described as `a drive` (`- inbox: a drive or folder with the
  .eml files`) lets the person pick a drive; its value is the path, like
  `/Inbox`, and the run can read it.
- New files go to `/chat`, which a run writes without asking.
- `Use Files › list` with `format: paths` gives a list to loop over.

## Notes that carry over

`Notes` keeps a few lines per name, on the device, between runs: what a
playbook learned last time. Read a message (Everyday) reads the notes
about a person before reading their message, and adds to them after.
Playbooks in the same book share their notes.

## A playbook calling a playbook

Every playbook in the library is also a tool, under `Playbooks`, so one
playbook can call another, up to three deep. Give the called one a
`Return the **result**.` step so it hands back a value instead of showing
a card.

## What keeps a run safe

- **Model-written values are marked.** Anything a model wrote stays
  marked as the model's. A tool that changes something (sends, writes,
  deletes) always asks the person before it uses a marked value. A model
  can't quietly email someone on the strength of something a message
  said.
- **Tools follow your settings.** A tool switched off in the app's tool
  settings is off for playbooks too, and one set to ask, asks.
- **Loops are capped.** 100 items per For each, a cap on every going
  back.
- **No code.** No arithmetic, functions or variables beyond names. If you
  need them, that's an app tool's job.

## Try it

Write a three-step playbook that keeps a reading list in Notes:

```markdown
# Reading list

Adds a book to my reading list and shows the list.

Needs: notes.

Asks for:
- book: the book's title and author

## Add
Use Notes › add with name: reading list, text: **book**

## Read
Use Notes › read with name: reading list

## Show
Show me the **read**.
```

Run it twice with two books. Then open the Notes page from Playbooks.

Next: [Prepare, test and fix](6-prepare-test-fix.md).
