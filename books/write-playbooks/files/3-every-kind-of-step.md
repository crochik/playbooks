# 3. Every kind of step

**The goal of this chapter:** know every kind of step there is, so you
can pick the right one, and know which words the app runs itself and
which go to a model.

The example is [Recipe to shopping list](../playbooks/shopping-list.md).
It uses most of what's here.

## The rule behind all of it

A step's first words decide what runs it. A step that starts with one of
the app's own phrases (*For each*, *Keep only*, *If*, *Ask me*, *Show
me*, *Use*, *Sort*, *Call them*, …) is run by the app, with no model. Anything
else is **prose**, and a model writes it. The app's phrases read like
English on purpose: a person should be able to read a playbook without
knowing there's a format.

## Writing: prose steps

```markdown
## Summary
Summarize the **notes** in three bullets for someone who missed the
meeting.
```

A model gets the text with the values filled in, and its answer becomes
**summary**. Say everything it needs: the audience, the length, the form.

## Answers with fields

End the prose with a colon and a list of fields, and the model answers
with exactly those, as values the next steps can use:

```markdown
## Ingredients
Read the **recipe** and list every ingredient it uses, with the amount.
Answer:
- ingredients: a list of ingredients, each with its amount, like 2 onions
```

The fields are described the same way as **Asks for** (chapter 2), so
`yes or no`, `a, b or c`, `whole number` and `a list of …` all work, and
the app makes sure the answer has that shape. A yes-or-no field can carry
its question after a colon (`yes or no: is it at home?`), and so can a
choice that starts with `one of`. Other words after the type turn the field
into plain text, so put those in the prose above. A field list is the single
most useful habit in a playbook: it turns "some text" into values you can
loop over, filter, check and show as a table. A step with fields gives
back a value per field: here, **ingredients**.

## Doing something for each item

```markdown
## Sort
For each of the **ingredients**, decide which aisle it is in and whether
it is in **have**, what I already have at home:
- item: the ingredient and its amount
- aisle: produce, dairy, meat, bakery, pantry or frozen
- at home: yes or no
```

`For each of the **items**, …` runs the rest of the step once per item,
each in its own short request, so a long list doesn't crowd a small
model. Inside, the item is the singular (**ingredient**), or **item**.
Results come back as a list, one entry per item, named after the step:
**sort**.

Two limits keep runs sane: at most 100 items, and no loop inside a loop.
If you need one, the inner part is a playbook of its own, which this one
can call (chapter 5).

## Copying fields, with no model

When a step only picks fields an item already has, such as the name and
phone from what a tool returned, end the line with `copy:`

```markdown
## Contacts
For each of the **leads**, copy:
- name: **first name** **last name**
- phone: **mobile** or **phone** or "missing"
- city: **address city**
```

The app fills these in itself, so it is instant and nothing gets
mistyped. Each field is only names in bold: side by side they are joined,
and `or` gives something to use when the one before is empty. Use the
item's own field names, as words: `createdDate` is **created date**, and
**address city** is the `city` inside `address`. Describe a field in words
instead and a model fills it, one request per item.

## Keeping some and leaving out others

```markdown
## To buy
Keep only the **sort** where at home is no.
Call them **to buy**.
```

`Keep only the **items** where …` and `Leave out the **items** whose …`
filter a list. When the condition is one the app can check itself (below)
no model is asked; otherwise a model judges each item.

## Putting a list in order

```markdown
## By aisle
Sort the **to buy** by **aisle**, A to Z.
```

The app sorts by a field the items have: `newest first`, `oldest first`,
`highest first`, `lowest first` or `A to Z`. Items without the field come
last. Don't ask a model to sort; it loses rows. When a tool can return its
results in order, let the tool do it.

## Naming a result

`Call them **to buy**.` or `Save as **draft**.` gives the step's result a
name of your choosing instead of the step's. Use it when the step's name
reads badly as a value, or when two steps would otherwise have the same
name.

## Conditions and going elsewhere

```markdown
## Stop if none
If there are no **ingredients**, stop.
```

- `If <condition>, stop.` ends the run.
- `If <condition>, go to <Step>.` jumps. Going **back** always takes a
  cap: `If not, go to Draft, at most twice.`
- `If yes` and `If not` follow a step that asked a yes-or-no question.
- `Repeat until <condition>, at most 3 times.` repeats the step; always give it a cap.

**Conditions the app checks with no model:** `there are no **x**`, `**x**
is empty`, `**x** is not empty`, `more than`, `fewer than`, `at least` or
`at most N **x**`, `**x** contains "text"`, `**x** is <value>`, and a
yes-or-no field. Anything else is judged by a model. Prefer the app's
forms: they're free, instant and always the same.

## Asking the person mid-run

- `Ask me for:` then a field list shows a form, like **Asks for** but in
  the middle of a run: for a detail that only matters after an earlier
  step.
- `Ask me whether <question>?` is a yes-or-no question to the person.
  Follow it with `If yes, …` or `If not, …`.

Ask for everything you can up front, under **Asks for**. A run that
stops halfway to ask is fine when it must, annoying when it needn't.

## Results

- `Show me the **summary**.` shows a card with Copy, Save as and Send to
  chat.
- `Show me the **items** as a table.` shows a list of fielded answers as
  a table, one column per field.
- `Return the **table**.` ends the run with that value. Use it in a
  playbook meant to be called by a chat or another playbook: the caller
  gets the value instead of a card.

## Checks, tools and setting up

These get chapters of their own:

- `Check: <yes-or-no question>`, a step that is only a question, and
  `Done when:`, the list every result is held against: chapter 4.
- `Use Source › tool with …` calls one of the app's tools, and `Needs:`
  and `Set up …` say what a playbook needs: chapter 5.

## Try it

In a copy of [Recipe to shopping list](../playbooks/shopping-list.md):

1. Add `- people: whole number (default: 2)` under **Asks for**.
2. Change *Ingredients* to scale the amounts for **people**.
3. Add a step after *To buy* that leaves out the pantry items:
   `Leave out the **to buy** whose aisle is pantry.`
4. Sort what is left by **aisle**, A to Z, before it is shown.

Prepare and run it with a recipe for four. Look at the Steps tab: which
steps did the app run itself?

Next: [Checks that catch mistakes](4-checks.md).
