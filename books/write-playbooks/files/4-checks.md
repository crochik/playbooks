# 4. Checks that catch mistakes

**The goal of this chapter:** write checks that catch the mistakes a
model actually makes, and send it back to fix them without ever looping
forever.

The example is [Headline writer](../playbooks/headline-writer.md).

## Why a check works

A model is better at judging than at getting everything right the first
time. Asked "write five headlines under twelve words that only say what
the article says", it will sometimes write a thirteen-word one, or promise
something the article doesn't. Asked afterwards "is every headline under
twelve words, and does each say only what the article says?", it spots
the problem far more often. A check uses that: write, then judge, then
write again if needed.

The judging request is short and asks for only yes or no, so it is cheap,
and a small model can do it.

## Writing a check

```markdown
## Check
Is every one of the **headlines** under twelve words, and does each say
only what the **article** says?
If not, go to Headlines, at most twice.
```

There are two ways to write one:

- **A step that is only a question**, ending in `?`, as above.
- **`Check: <question>`** on a line of its own, when the step has other
  lines too.

The answer is yes or no. The next line says what to do with it:

- `If not, go to Headlines, at most twice.` goes back to an earlier step.
- `If not, Headlines again, at most twice.` says the same thing.
- `If not, stop.` ends the run rather than show a bad result.
- `If yes, go to Show.` skips ahead.

## The cap is the point

Going back always takes `at most N` (or `once`, `twice`). Leave it out and
the Steps tab warns you, and the app stops going back after three times
anyway: say the number you mean. When the cap is reached, the run notes it and
goes on with what it has. That's deliberate: a run that ends with a
flagged result is more useful than one that never ends, and a model that
failed twice will usually fail a third time. Two is right for most
checks.

## Good questions

A good check asks about something you can see in the result.

| Weak | Better |
| --- | --- |
| Is the summary good? | Does the summary mention every decision in the **notes**? |
| Is it accurate? | Does each headline say only what the **article** says? |
| Is the reply OK? | Is the reply under 80 words, polite, and does it answer their question? |
| Did it work? | Does every row have an owner and a date? |

- **One question, or a few short ones joined with "and".** Each part
  should be something a reader could tick.
- **Name the values it checks against** (`the **article**`), so the
  judging model gets them.
- **Check what models get wrong**: missing items, made-up facts, the
  wrong length, the wrong format, an option that wasn't on the list.

## Let the app check what it can

Some checks need no model at all. Use the app's own conditions (chapter
3) wherever they fit:

```markdown
## Enough
If fewer than 3 **ideas**, go to Ideas, at most twice.
```

```markdown
## Has owner
If **owner** is empty, go to Find owner, at most once.
```

These cost nothing, take no time and never disagree with themselves.

## Say what a good result is: Done when

A check decides what happens inside a run. `Done when:` looks at what came
out, on every run. It goes at the top, after **Needs** and **Asks for**:

```markdown
Done when:
- there are at least 3 **headlines**
- the **best** is at most 12 words
- the **best** says only what the **article** says
```

Write one sentence per line, about a step's result in bold. The app checks
the first two itself: it counts, compares columns and order, and looks for
text or an empty field. A model judges the third, after the run. FORMAT.md
in the repository lists every form the app knows; prefer those.

If a line fails, the app has the model do that part once more when it can.
If it still fails, the result shows with what is wrong above it. A run
also stops to ask before a step that changes something, such as sending an
email.

- **Write what holds every time**: how many, which columns, what order,
  which format. Not a name or a number from one run, since the next run has
  other data.
- **Say "at most 10", not "exactly 10"**, when there may be fewer.
- **Three to six lines are plenty.**

## Where checks go

- **After any step whose mistakes would be expensive later**: before a
  tool sends an email, before a table you will act on.
- **Not after every step.** A check per step doubles the model calls.
  Check where a mistake is likely and matters.
- **Pick from a list, then check it's from the list.** Compare options
  in the Everyday book does this: *Does the recommendation name one of
  the options?* Models drift to an answer you didn't offer.

## Try it

In a copy of [Headline writer](../playbooks/headline-writer.md), add a
second check after *Pick*:

```markdown
## Check pick
Is the **best** one of the **headlines**, word for word?
If not, go to Pick, at most twice.
```

Then add a `Done when:` list at the top with `the **best** is at most 12
words`.

Run it on a short article. Then open the run's steps: each check shows
its question, its answer, and whether it went back.

Next: [Tools and what a playbook needs](5-tools-and-needs.md).
