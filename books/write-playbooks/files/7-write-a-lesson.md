# 7. Write a lesson

**The goal of this chapter:** turn something you understand about AI, or
about the app, into a lesson people learn from by trying it, not by
reading about it.

Open [Split a job into steps](../lessons/switchboard-6.1.md) beside this
page: it's the worked example.

## Why lessons work the way they do

People don't change their picture of something by reading that it's
wrong. They change it when they bet on what will happen and see
something else. So every lesson has the same loop:

1. **Predict.** The learner commits to an answer, before trying.
2. **Try it.** They do it, in a practice chat, on a real model.
3. **What happened.** The guide compares the result with their bet, and
   explains the gap.
4. **Check.** One question that uses the idea in a new situation.

A wrong prediction isn't a failure; it's the lesson working. So start
from a **misconception**: something most people believe that isn't so.
*"The same question gets the same answer." "The model remembers me."
"One clear prompt is enough."* If nobody would predict wrong, there's
nothing to learn by trying.

## Shape of a lesson file

A lesson is a playbook with teaching steps, so it lives in a book's
`lessons/` folder and is listed in the book's `README.md` (the outline:
see FORMAT.md). It starts with front matter:

```yaml
---
id: switchboard.6.1        # path.number, matching the README
path: switchboard          # explorer, developer or switchboard
unit: "6.1"
title: Split a job into steps
level: intermediate        # beginner, intermediate or advanced
minutes: 10
runs_on: local             # local, local-cloud-optional, cloud-required
requires: { tools: none, context: 8K }
summary: One long prompt against three short ones. Which one misses less?
---
```

The **path** is the audience: *explorer* for curious people (no code),
*developer* for people building with AI, *switchboard* for using the
app. `summary` is the line people decide by: make it a question or a
promise, not a topic.

## The teaching steps

Each `##` heading from this list is one card in the guide, shown one at a
time beside the practice chat:

- **`## Read`**: a few sentences. Set up the experiment; don't explain
  the answer yet.
- **`## Predict`**: the question, then the choices as a list, the right
  one marked `- [x]`. Three choices, all plausible.
- **`## Try it`**: what to do. Option lines come first, straight under
  the heading: `Wait for: a reply` (or `2 replies`, `a new chat`,
  `nothing`), `Temperature: 0`, `New chat each time: yes`, and `Prompt:`,
  the exact message, which the learner can send as it is. Then a blank
  line and the instructions.
- **`## What happened`**: `### If right` and `### If wrong`, each saying
  what they saw and why.
- **`## Check`**: a question with the right choice marked, then `### Why`.
- **`## Look`**: opens *What the app sent*, every request the lesson
  made, with your text saying what to notice. The best way to show that
  "the model sees only what's sent".
- **`## Studio`**: a view for an idea a chat can't show, such as the
  next-word sampler.
- **`## Local vs cloud`**: always last. What changes on a cloud model,
  what it costs, who sees the words.

## Judging what really happened

A prediction can be right while the model did something else this time.
Two ways to make *What happened* follow the run instead of the bet:

- **`Watch: send_email mentioning billing@x.example`** for lessons with
  tools: did the model call that tool (with that text in its inputs)?
  Branches: `### If it did`, `### If it didn't`.
- **`Judge: Does the last table list five open promises…?`** asks the
  lesson's model, at temperature 0, to read the transcript and answer yes
  or no. Branches: `### If yes`, `### If no`. Ask one plain question about
  something visible in the transcript.

Write both branches as teaching. In Split a job into steps, *If no* is
not "try again": it's where the lesson introduces checks.

`Expect:` on a Try it says what the step is for. The learner never sees
it; the lesson eval uses it to find lessons that miss their point on a
given model.

## Notebooks, files and tools

For lessons where the model does real work on documents, add to the
front matter `layout: notebook`, `tools: [documents, outbox]` and
`documents: [files/notes.md]`. The files sit at the top, each `Try it`
with a `Prompt:` becomes a cell the learner can run and rerun, and the
model can search and read the documents and "send" pretend email that
the app asks about first. *Text that gives orders* in Learn AI 2 is the
full example.

## Skills, notes, servers and talk

A `Try it` in the practice chat can put a button in the step with `Open:`:
`settings.skills`, `settings.memory`, `mcp.addDemo` (a small demo server),
`settings.mcpServers`, `settings.models` or `talk.start`. What the learner
adds there goes away with the lesson, except a model. *Know-how in a folder*
in Learn AI 2 is an example, and it runs in AI Player and Switchboard alike.

## Lessons inside the app

A lesson about the app itself runs in the app, with the guide docked
beside it: add `runs_in: app`. A `Try it` can then open a screen with
`Open:` (a command palette action, such as `playbook.ai` or
`project.new`) and wait for what the learner does (`a model is added`,
`a project is created`…). *Write a playbook with AI*, in the Get to know
Switchboard 2 book that comes with Switchboard, is one. Other apps can't run
these, so keep them for books about the app.

## Habits of good lessons

- **One idea per lesson.** If you need "and" to say what it teaches,
  it's two lessons.
- **Short cards.** The learner is reading beside a chat; three or four
  sentences a card.
- **Runs on a free model on the device.** Say in Local vs cloud what a
  cloud model would change.
- **Never ask for anything personal**: no passwords, keys, real names or
  addresses. Lessons run in a practice chat that touches nothing of the
  learner's; keep it that way.
- **Test it.** Take it yourself, on the smallest model it claims to run
  on, and answer every Predict wrong once to read the other branch.

## Trying a lesson while you write it

In Learn, open **Lesson store**, choose **Open a folder…** and pick your
book's folder. Learn reads it again each time, so edit, go back, and the
change is there. Errors name the file and line.

## Try it

Write the Predict for a lesson on something you've seen people get wrong
about AI. Three choices, one right, the other two what people actually
believe. If you can't think of a believable wrong answer, pick a
different idea.

Next: [Books, sharing, and writing with AI](8-books-and-ai.md).
