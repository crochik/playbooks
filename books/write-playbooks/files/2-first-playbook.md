# 2. Your first playbook

**The goal of this chapter:** write a playbook from an empty page, run it,
and know what each line you wrote does.

We'll build [Thank-you note](../playbooks/thank-you-note.md). Open it
beside this page.

## Start a playbook

In Switchboard, open **Playbooks** and press **New playbook**. The editor
has three parts:

- **Source**: the markdown you write.
- **Steps**: how the app reads each step, and any problems, with the line
  they are on. Tap a problem to jump to it.
- **Run**: the playbook running, step by step.

On a wide screen Source is on the left and the other two are tabs on the
right. On a phone all three are tabs.

## The top: title, description, inputs

```markdown
# Thank-you note

A short, warm thank-you note that says what the person did and why it
mattered.

Asks for:
- who: who you are thanking
- what: what they did for you
- tone: warm, playful or formal (default: warm)
```

- **`# Title`** is the playbook's name in the library, in the command
  palette (*Run Thank-you note*) and when a chat runs it as a tool.
- **The description** is the paragraph under it. Write it for someone
  deciding whether to run it, and for a model deciding whether to call it:
  what it does, and what it gives back.
- **`Asks for:`** is the form the person fills in before it runs. Each
  line is `- name: what it is`. The description decides the kind of
  field:

| You write | The person gets |
| --- | --- |
| `who you are thanking` | a text box |
| `yes or no` | a switch |
| `whole number`, `number`, `date` | a number or date picker |
| `warm, playful or formal` | a choice of those three |
| `a list of names` | a list |
| `a drive` | a pick of the app's drives (chapter 5) |
| `optional` at the start or end, or `(default: warm)` | not required |

The name before the colon is how the rest of the playbook refers to the
value: `**who**`, `**what**`, `**tone**`.

## The steps

```markdown
## Draft
Write a thank-you note to **who** for **what**, in a **tone** tone.
Name what they did and one way it helped. Four sentences at most, no
subject line, signed "Me".

## Show
Show me the **draft**.
```

- **Each `##` heading is a step**, run in order. The heading is its name.
- **A name in bold is a value.** `**who**` is replaced by what the person
  typed. Bold is how the app knows which words are values; plain words
  are just words.
- **A step's result is named after the step.** *Draft* gives back
  **draft**, which *Show* uses. (Chapter 3 shows how to name it
  something else.)
- **Prose is for a model.** *Draft* doesn't start with any of the app's
  own words (*For each*, *If*, *Show me*, *Use*…), so a model does it: it
  gets the step's text, with the values filled in, and nothing else.
- **`Show me the **draft**.`** puts the result on a card with Copy, Save
  as and Send to chat.

Notice what *Draft* says: who, what, which tone, what to include, how
long, how to sign. Each step's text is the whole of what its model sees,
so say everything it needs there. It doesn't see the other steps.

## Prepare, then run

The status under the title says what's left: *1 step to read*, *2
problems* or *Ready*.

**Prepare** reads every step written as a sentence once and decides what
it is: something a model writes, or a call to one of the app's tools. The
Steps tab shows each reading (*The model writes this*). The readings are
saved beside the playbook, so the next run doesn't need to decide again.
A step you write in the app's own words (*Show me…*) needs no reading.

Then press **Run** (Cmd or Ctrl + Enter). Fill in the form; each step
shows its result as it finishes.

## Change it, then run it again

The best way to learn the format is to change a playbook and see what
happens:

1. Add a field: `- detail: one thing you'd like them to know (optional)`.
2. Use it in *Draft*: `If there is a **detail**, say it in one sentence.`
3. Press Prepare (the edited step needs reading again), then Run.

## Try it

Open [Thank-you note](../playbooks/thank-you-note.md), press **Copy to
edit**, and add a step between *Draft* and *Show*:

```markdown
## Shorter
Rewrite the **draft** in two sentences, keeping the thanks and what they
did.
```

Then change *Show* to show **shorter**. Prepare, run, and compare.

Next: [Every kind of step](3-every-kind-of-step.md).
