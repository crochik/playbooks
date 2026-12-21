# 8. Books, sharing, and writing with AI

**The goal of this chapter:** put your playbooks and lessons in a book
people can find and trust, share it, and use the editor's AI chat to
write faster without giving up the authorship.

## Why books

A playbook on its own is a tool. A book says what it's for. The cover
helps someone decide whether to get it; the index is the first page they
read, where you say what's inside, in what order, and why. Playbooks and
lessons in the same book also share their notes and files, so one can
leave something for the next.

## The folder

```
books/my-book/
  COVER.md       what the book is, shown before it's opened
  INDEX.md       the first page
  playbooks/     name.md, and the name.lock Prepare writes
  lessons/       lessons, with README.md as their outline
  files/         pages, examples and pictures the book links to
```

The folder name is the book's id: lower case letters, digits, dots and
dashes. This book is `write-playbooks`.

## The cover

```markdown
---
title: Write your own playbooks
author: Your name
tags: [authoring, playbooks]
description: "One sentence for lists: what it does, for whom."
---
# Write your own playbooks

**The goal:** what someone gets from this book, in one sentence.

A paragraph or two of context: the problem, and how the book goes at it.
```

People search and filter by the title, description and tags, so make
them say what the book does, not what it's about. Quote any value with
`: ` in it, or the line is silently dropped.

## The index: goal, theory, how it applies

Good index pages in this repository share a shape:

1. **The goal.** What the reader can do after.
2. **A little theory.** The one or two ideas that make it work, and why.
3. **What's inside, and how it applies.** Each playbook or lesson with a
   link, what to use it for, and what it won't do.

Links open the book's own things:

```markdown
[Thank-you note](playbooks/thank-you-note.md)   opens the playbook
[Split a job](lessons/switchboard-6.1.md)       opens the lesson in Learn
[Chapter 1](files/1-think-in-steps.md)          opens a page over the book
![a diagram](files/diagram.png)                 draws a picture from the book
[the docs](https://example.com)                 opens the browser
```

Paths are relative to the file they're in, as on GitHub; a path starting
with `/` starts at the book's folder. Links can't leave the book.

## Trying a book while you write it

In Switchboard on a computer, open **Playbooks**, choose **Open folder**
and pick the `books/` folder of your clone. Each book shows with its
cover, and the app reads the files again each time, so edits show
straight away.

## Sharing it

Everything in the official repository is open to contributions: fork it,
add or change a book, and open a pull request. A quick check looks at
names, sizes, links and each book's shape; a maintainer runs the app's
full checks before it's merged. Read
[how to contribute](https://github.com/crochik/playbooks/blob/main/CONTRIBUTING.md)
first. Everything there is shared under Creative Commons Attribution, so
only contribute what you wrote.

## Writing with the AI chat

The playbook editor has an AI chat beside the source. Open it with the
sparkle button, or start a playbook with *Write a playbook with AI* from
the command palette. It comes preloaded with the format, and with every
tool this app has in the exact `Use Source › tool` form, and it works on
the playbook you have open:

- **It reads what's in the editor**, unsaved edits included, with the
  problems the Steps tab shows.
- **It writes into the editor.** A draft or a change replaces the source;
  nothing is saved until you save. **Undo** in the chat puts the previous
  version back.
- **It checks its own drafts** against the app's checker before it hands
  them to you, and fixes what it can.
- **On a lesson**, it knows the lesson format too.

### Two models: one writes, one runs

The chat is the **writer**. It starts on a cloud model when you have one,
and **Prepare** reads the steps with it too: a strong model writes the
steps and readings once. **Run** has its own **Test on** model, which
starts on a model on your computer, because that's what the playbook is
for: a small, free model following steps a strong one wrote. If a draft
only works on the writer, a step is doing too much.

The chat knows which models your app has, on your computer or in the
cloud, and writes the playbook's `model:` front matter (chapter 5) for
the smallest one it expects to follow the steps. Test on starts on a
model that meets it, and the picker marks the ones that don't.

### Servers are requirements

Above the chat are your MCP servers. Pick the ones the playbook should
call: each goes into its `Needs:` line, which is what asks someone running
it to set that server up, and the chat gets its exact tools. **Add
server** connects one you don't have yet.

### Asks that work

- *"A playbook that takes pasted meeting notes and gives me a table of
  action items with owner and date. Check nothing is missing."*: say the
  input, the output and what good looks like.
- *"Split the Find step: it's doing two jobs."*
- *"Write the mail step as an exact tool call."*
- *"Why does step 3 warn about **item**?"*
- *"Turn this into a lesson on why steps beat one prompt, for
  beginners."*

### Stay the author

A drafted playbook is a draft. Read it with chapter 6's eye before you
run it: one job per step, named answers, capped checks, a result. Run
[Review a playbook](../playbooks/review-a-playbook.md) on it. And prepare
it with a strong model: the chat can be a small one, but the reading
that every run follows should be good.

## Try it

Open a new playbook with the AI chat and describe a job from chapter 1's
list. When the draft lands, change one step by hand and one by asking the
chat. Prepare, run, and save it. Then, if it's useful to others, give it
a book.

Back to [the start](../INDEX.md).
