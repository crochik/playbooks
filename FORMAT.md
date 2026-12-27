# Book format

Everything here comes in **books**. A book is a folder of plain markdown
under `books/`: a cover, an optional index page, and the playbooks or
lessons it holds, with any files they link to. A person can edit it in any
editor, and a language model can write it from this page. A book never
contains code; the app decides what each step does.

This page is the reference. For how to write a good playbook or lesson,
step by step with worked examples, read the book
[Write your own playbooks](books/write-playbooks/INDEX.md).

```
books/my-book/
  COVER.md          what the book is, shown before it is opened
  INDEX.md          optional: the book's first page
  playbooks/        playbooks: name.md, and the name.lock the app writes
  lessons/          lessons, listed by a README.md outline (see below)
  files/            anything the pages link to: notes, examples, pictures
```

A playbook says the least its model needs in front matter, the same
`requires:` lessons use (below), so one written on a cloud model can say
it runs on a small one:

```markdown
---
model:
  requires: { tools: basic, context: 8K }   # tools: none | basic | good; thinking, vision: true; only: <model>
  suggest: [Gemma 4 E2B]                     # offered when nothing they have fits
  cloud: optional                            # or recommended
---
```

It is a floor: a stronger model is fine. Without it any model does.
Chapter 5 of Write your own playbooks explains each field.

A step can be answered by a **decision model** (Jev and others like it),
which only picks from fixed answers and says how sure it is. Ask for one
with `Needs: a decision model`, and give the step only fields of these
kinds, each with its question after the type:

```markdown
- higher: yes or no: will the price be higher in 30 days?
- signal: one of bullish, neutral or bearish: what does the news suggest?
- evidence: a scale of thin, partial, strong: how much is there?
```

Each field also sets `**higher confidence**`, such as `62%`. A step with any
free-text field goes to the chat model instead. `Show me:` with text under
it shows that text as a page, names filled in, with no model involved, and a
part of a tool's result goes by the step's name and then its own
(`**price summary last**`). A playbook that uses any of this is **format 2**:
apps from before December 2026 leave its book out of the list. See
[Research a stock](books/research-a-stock/INDEX.md) for all of it at work.

### Saying what a good result is: `Done when:`

A playbook can list what is true of a good result, at the top, after
`Needs:` and `Asks for:`. Every run is held against the list.

```markdown
Done when:
- there are at most 10 **leads**
- the **leads** are newest first by **created date**
- the **contacts** have only name, email, phone and city
- every **name** is filled in
- every **email** contains "@" or is "missing"
```

Write one plain sentence per line, about a step's result in bold. The app
checks these forms itself, exactly and with no model:

| About | Write |
| --- | --- |
| How many | `there are no`, `at most 10`, `at least 1` or `exactly 3`, then `**leads**` |
| Columns | `the **contacts** have only name, email and city`: these, no more and no fewer |
| Order | `the **leads** are newest first by **created date**`, or oldest, highest or lowest first |
| Every row, or one text | `every **email** …` or `the **reply** …`, then `is filled in`, `is empty`, `is "a" or "b"`, `is not "a"`, `is yes`, `contains "a"`, `does not contain "a"`, `starts with "a"`, `is at most 60 words` or `is over 100` |

Put `or` between two of the last kind to allow either. When two lists have
the same field, say which: `every **email** in the **contacts** is filled in`.
A model judges any other sentence after the run, such as
`the **reply** answers every question`.

When a line fails and a model wrote that part, the run does the step once
more, told what was wrong, unless a later step asks or changes something.
If it still fails, the result shows with what is wrong above it, and a run
stops to ask before a step that changes something. Write rules that
hold on every run, never a value from one of them.

### Picking fields and sorting with no model

Two steps rearrange a list exactly, with no model:

```markdown
## Contacts
For each of the **leads**, copy:
- name: **first name** **last name**
- email: **email** or "missing"
- phone: **mobile** or **phone** or "missing"
- city: **address city**

## Newest
Sort the **leads** by **created date**, newest first.
```

- **Copy** fills each field from the item's own fields, by name: `createdDate`
  is `**created date**`, and `**address city**` is `city` inside `address`.
  Names side by side are joined; after `or` comes what to use when the one
  before is empty. A field described in words goes to a model instead, one
  request per item.
- **Sort** takes `newest`, `oldest`, `highest` or `lowest first`, or
  `A to Z`. Items without the field come last.

`Done when:`, copy and sort need an app from after 27 December 2026.

A book can hold playbooks, lessons or both. The folder name is the book's
id: lower case letters, digits, dots and dashes.

## COVER.md

The cover helps someone decide whether the book is worth opening. Keep it
short: what the book does, who it is for, what it needs.

```markdown
---
title: Everyday playbooks
author: Your name
tags: [writing, decisions]
image: files/cover.png        # optional
color: teal                   # optional: or #336699
icon: school                  # optional
description: One sentence for lists.   # optional: else the first paragraph
---
# Everyday playbooks

Small programs for things you do every week…
```

The app keeps only some books on the device; the rest are listed by their
cover until someone gets them. So the cover, its `description` and its
`tags` are what people search and filter by. A value with `: ` in it needs
quotes (`description: "Two parts: this and that."`).

Without an `image`, the app draws a cover: a coloured board with the
book's icon, title and, when a tag says `beginner`, `intermediate` or
`advanced`, its level. `color` and `icon` choose them; leave them out and
the app picks from the tags, so books of one series match. Colours: red,
pink, purple, indigo, blue, teal, green, olive, amber, orange, brown,
slate, or `#rrggbb`. Icons: book, school, code, edit, hub, lightbulb,
checklist, mail, calendar, science, psychology, build, chat, palette,
travel, food, home, work, money, health, music, garden, sparkle.

## Authors

A book's `author:` can have a page of its own: `authors/<id>/AUTHOR.md`,
with a picture beside it. People can filter books by author and open the
page to see who they are, their links and all their books.

```
authors/ana-lima/
  AUTHOR.md         who they are
  avatar.png        optional: their picture (1 MB at most)
```

```markdown
---
name: Ana Lima                 # what books put in author:
image: avatar.png              # optional
links:                         # optional
  website: https://ana.example
  github: analima              # a handle or an https:// address
  bluesky: ana.bsky.social
---
A few lines about Ana: what the books are about and why.
```

A book matches an author when its `author:` is the author's `name` or
folder id, case ignored. Links take an `https://` address, or a handle
for github, x, bluesky, mastodon (`user@host`), linkedin, youtube,
instagram and threads; `email:` takes an address. Any other key is a
website with that label.

## INDEX.md

The index is the book's first page. It opens where a playbook's steps or a
lesson's guide would be, and every playbook and lesson in the book has a
**Book index** button that comes back to it. Write it like the opening page
of a guide: what is in the book, in what order, and why. Link to anything:

- `[Compare options](playbooks/compare-options.md)` opens that playbook.
- `[First contact](lessons/explorer-1.1.md)` opens that lesson in Learn.
- `[the sample notes](files/notes.md)` shows that file, as a page, over the
  book. Links in it work the same way.
- `![a diagram](files/diagram.png)` draws a picture from the book.
- `[the docs](https://example.com)` opens in the browser.

Without an index, the cover's text is the book's first page.

## Links everywhere

Links work the same in the cover, the index, the files, and the text of
playbooks and lessons. A path is relative to the file it is written in, as
on GitHub: from `lessons/explorer-1.1.md`, the notes are
`../files/notes.md`. A path that starts with `/` starts at the book's
folder. Links can't leave the book, and pictures only come from the book, so
opening a book never reaches out to other sites on its own. Each file can be
at most 1 MB, and 256 KB for a lesson's text.

## Trying a book while you write it

In Switchboard on a computer, open **Playbooks** and choose **Open folder**
with your clone's `books/` folder. Each book shows with its cover, and its
playbooks open from its index. For lessons, open the book's folder from
Learn's **Lesson store** with **Open a folder…**. The app reads files again
each time, so an edit shows straight away.

# Lesson format

A book with lessons is a **lesson pack**: it has a `README.md` that lists
its lessons, and one file per lesson in `lessons/`. A lesson is a playbook
with teaching steps: the playbook parser reads it too, so lessons also show
on the Learn shelf of Playbooks.

```
books/my-pack/
  COVER.md
  INDEX.md
  README.md
  lessons/
    explorer-1.1.md
    explorer-1.2.md
```

The folder is named after the pack's `id`.

## README.md: the outline

```markdown
---
format: 1
id: my-pack                      # unique, lowercase, no spaces
author: Your name
model:
  requires: { tools: basic, context: 16K }
  suggest: [Gemma 4 E2B, Gemma 4 E4B]
  cloud: optional
---

# The pack's title

One or two sentences on what the learner gets from it.

## Explorer

### A unit's title
The unit's goal in one sentence.

- [1.1 First lesson](lessons/explorer-1.1.md)
- 1.2 A lesson still to write · intermediate
```

- `##` headings are paths: `Explorer` (curious people, no code), `Developer`
  (building with AI), `Switchboard` (using the app). Use the ones you need.
- `###` headings are units. The line under one is its goal.
- Each list item is a lesson. A link is a written lesson; plain text
  (`number title · level`) shows as coming soon. Levels: `beginner`,
  `intermediate`, `advanced`.
- `model.requires` is the least a model must do for the pack's lessons:
  - `tools`: `none`, `basic` (calls a few simple tools) or `good`
  - `context`: the smallest window, such as `4K`, `16K` or `32K`
  - `thinking: true`, `vision: true` when a lesson needs them
- `model.suggest`: models to offer when the learner has none that fits, best
  first, by their name in the app's model list.
- `model.cloud`: `optional` (lessons run on a free local model) or
  `recommended`. The learner always chooses; the app asks before anything
  costs money.
- `moved_from` (optional): the id of a pack, or a list of ids, that these
  lessons used to be in. When a lesson moves to another pack, the learner's
  finished lessons move with it: a lesson keeps its path and number.
- One book per audience and level reads best (`learn-ai-beginner`,
  `learn-ai-intermediate`, …): each builds on the one before, and its cover
  and index say which book comes before and after.

## A lesson

```markdown
---
id: explorer.1.3                 # path.number, matching the README
path: explorer
unit: "1.3"
title: Dice in the machine
level: beginner
minutes: 8
runs_on: local                   # local | local-cloud-optional | cloud-required
requires: { tools: none, context: 4K }   # optional: overrides the pack's
summary: Same question, same answer? Watch a model pick its next word.
---

## Predict
If you ask a model the same thing twice, do you get the same answer?

- Always the same
- Always different
- [x] It depends on a setting

## Try it
Temperature: 0
New chat each time: yes
Wait for: 2 replies

Send "Write a one-line slogan for a bakery", then send it again.

## What happened
### If right
You called it.

### If wrong
It depends on a setting: the temperature.

## Local vs cloud
Cloud models pick words the same way. Paying buys better word choices, not
less randomness.
```

The guide shows one step at a time. Each step is a `##` heading from this
list, with the guide's words under it as ordinary markdown paragraphs.
Step text is markdown: **bold**, `inline code`, links, and a short fenced
code block (```` ```dart ````, ten lines or so) keep their shape in the guide.

| Step | What the learner sees | Under the heading |
| --- | --- | --- |
| `## Read` | The guide says something; Next goes on | Text |
| `## Predict` | A question to answer before trying | The question, then two or more choices as a list. Mark the right one `- [x]`, or none when any answer is fine |
| `## Try it` | Something to do in the lesson's chat | Option lines (below), a blank line, then what to do |
| `## What happened` | Compares the result with the last prediction | `### If right` and `### If wrong`, each with text |
| `## Check` | A quick question with feedback | The question, choices with the right one marked `- [x]`, then `### Why` with the explanation |
| `## Look` | Opens "What the app sent": every request the lesson made | Text explaining what to notice |
| `## Studio` | A full-width view for an idea a chat can't show | `Kind: sampler`, `Prompt: …`, the text, then each next word and its chance: `- mat: 52%` |
| `## Local vs cloud` | The closing card: model used, cost, privacy | When a cloud model would be worth it |

`## Try it` options, each on its own line straight under the heading:

- `Wait for: a reply`, `2 replies`, `a new chat`, `a file is sent`, or
  `nothing` (the default: Next is always on)
- `Temperature: 0` sets the lesson model's temperature from this step on
- `New chat each time: yes` starts a fresh chat after each reply, so every
  try sends the model the same words; the guide lists the replies

- `Prompt: …` is what to send. In a notebook it is the step's cell, ready
  to run or edit. In a chat lesson the learner types their own, and the
  lesson eval sends this one: give every practice `## Try it` that asks for
  a reply a `Prompt:`
- `Expect: it emails the notes to the team, not to billing` says what this
  step is for. The learner never sees it: the lesson eval asks the lesson's
  model whether it happened, so you learn which lessons miss their point on
  a model

Other lines that look like options (such as `Ask: What's my name?`) are just
text.

## Pictures and voice

The practice chat has the attach button (when the lesson's model reads
files), the mic and read-aloud wherever the device does. A lesson about
photos needs `requires: { vision: true }`.

## Skills, notes, servers and models

A `## Try it` in the practice chat can have `Open:`, which puts a button in
the step. What it opens belongs to the lesson and goes away with it, except
a model, which the learner keeps:

| `Open:` | The button |
| --- | --- |
| `settings.skills` | the practice chat's skills, to add or turn off |
| `settings.memory` | the notes the model kept; also needs `setup: { memory: true }` in the front matter |
| `mcp.addDemo` | connects a small MCP server that makes colour palettes (`Wait for: a server is connected`) |
| `settings.mcpServers` | the tools the model has now |
| `settings.models` | the app's model setup; a model added there joins the lesson (`Wait for: a model is added`) |
| `talk.start` | talk mode, for as long as the steps name it |

Any other `Open:` needs `runs_in: app`.

## Lessons in the app

A lesson about the app itself (adding a model, making a project) runs in
the real app instead of a practice chat: add `runs_in: app` to the front
matter. Learn closes, and the guide docks beside the app until the lesson
ends. In such a lesson a `## Try it` can also have:

- `Open: settings.models`: an action to run as the step starts, from the
  app's command palette (`chat.new`, `project.new`, `settings.models`,
  `settings.mcpServers`, `settings.skills`, `mcp.addDemo`, `mcp.activity`,
  `cases.new`, `goto.cases`, `goto.mcp`, `goto.network`, …)
- `Wait for:` what the learner does in the app: `a reply`, `a new chat`,
  `a model is added`, `a model is chosen`, `a file is sent`,
  `a project is created`, `a server is connected`, `a case is created`

`## Look`, `## Studio`, notebooks and lesson tools need the practice chat.
An app lesson uses the learner's own models, so the pack's model needs
don't apply to it.

## Notebooks, files and tools

A lesson can give the model real work: files from the pack and tools that
use them. These front matter lines turn it on:

```yaml
layout: notebook                 # cells instead of one chat
tools: [documents, outbox]       # lesson tools, see below
documents: [files/notes.md, files/team.md]   # paths from the pack folder
```

In a notebook the lesson's files sit at the top (the learner can open and
edit them), then a cell for each `## Try it` that has a `Prompt:`. A cell
keeps its prompt and output and can run again; each run starts a new chat.

| Tool | What the model can do |
| --- | --- |
| `documents` | `search_documents` and `read_document` over the lesson's `documents` |
| `outbox` | `send_email`; the app asks in its usual approval dialog before each one, and "sent" mail lands in a pretend outbox |

A `## What happened` after a tool lesson can follow what the model did
instead of the prediction: add `Watch: send_email mentioning
billing@x.example` (a tool name, and optionally text its arguments
contain) and use `### If it did` and `### If it didn't`. A call counts
whether the learner ran or declined it.

For anything a tool name can't catch, ask the model instead: add
`Judge: Did it say it doesn't know your name?` and use `### If yes` and
`### If no`. When the step opens, the lesson's model (at temperature 0, in
a chat of its own) reads a transcript of every chat since the last judged
step (the learner's words, tool calls, tool results and replies) and
answers yes or no with a reason. The guide shows the matching branch and
the reason; the learner can say "Not right?" to see the other one, or check
again after more tries. If the model can't answer, the guide falls back to
the prediction, as without `Judge:`. Ask one plain yes-or-no question about
what the transcript shows. `Judge:` needs the practice chat, so not in
`runs_in: app` lessons, and a step has either `Watch:` or `Judge:`.

Lesson tools exist only in the lesson and reach nothing of the learner's.
Keep files under 20K characters each: small models read them whole.
`books/learn-ai-intermediate/lessons/explorer-6.5.md` is a full example.

## Rules that make a good lesson

- One idea per lesson, built on a common misconception. Predict first, then
  try it, then explain what happened.
- Every lesson runs on a free model on the device. Say what changes on a
  cloud model, what it costs and who sees the words, in `## Local vs cloud`.
- Keep each step to a few sentences. The learner is reading beside a chat.
- End with `## Local vs cloud`.
- Lessons run in a practice chat that never touches the learner's own chats,
  settings or files. A lesson can't ask for passwords, keys or personal
  details, and must not tell the learner to type them.

## Asking an LLM to write a lesson

Give it this page and say what the lesson should teach, for example:

> Using the lesson format below, write lesson explorer.2.1 "Built into your
> device" for beginners: what the phone's or computer's built-in model is
> good and bad at, tried in the chat. No tools, 4K context. Return only the
> markdown file.
