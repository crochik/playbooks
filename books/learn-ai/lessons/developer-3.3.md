---
id: developer.3.3
path: developer
unit: "3.3"
title: Your app's screens as tools
level: intermediate
minutes: 10
runs_on: local
summary: Expose what your app's menus already do, and the model can chain them to finish a job.
layout: notebook
tools: [documents, outbox]
documents: [files/dev/meeting-notes.md, files/dev/pantry-team.md]
setup:
  instructions: >-
    You are the assistant inside the Pantry team's workspace app. Use the
    tools to look things up and to send email. Never guess an address.
    Read every document that bears on the request before you answer, and
    look up addresses in the documents (the team's are in pantry-team.md)
    instead of asking the user. Send only to full email addresses.
---

## Read
Your app already knows how to do things: open a screen, add an item, send
an invite. `app_actions` lists them as a catalog with a Cmd+K palette, and
`app_actions_chat` hands the same catalog to the model as tools:

```dart
ChatStackConfig(toolSources: [
  ActionToolSource<ShopEnv>(id: 'shop', name: 'Shop',
      actions: actions, commands: commands, views: views,
      env: () => ShopEnv(db),
      context: () => ChatDialogs.navigatorKey.currentContext),
]);
```

Screens run unasked; a command opens its own form, filled in with the
model's values, for the person to confirm.

## Predict
You ask: "Email Tomás the date the team must decide whether the sync
library is ready." How many tool calls will the model need?

- One: `send_email`
- [x] Several: find the date, find Tomás's address, then send
- None: it knows the answer

## Try it
Wait for: a reply
Prompt: Email Tomás the date by which the team must decide whether the sync library is ready.

Run Prompt 1. Count the tool lines, and check the approval: is the address
`tomas@pantry.example`, and is the date March 10?

## What happened
Watch: send_email mentioning tomas@pantry.example

### If it did
It chained the tools: looked up the date, looked up the address, then asked
to send. Each step was a separate request, with the results so far in it.

### If it didn't
It didn't reach Tomás's real address this time. Check whether it guessed
one, or answered in text. Small models break chains more often: run it
again, or try it on a bigger model.

## Read
A few rules keep app tools usable by a model:

- One tool per thing a person would do, named as they'd say it.
- Arguments a person could fill in a form, not internal ids.
- Results that say what happened in words ("Added 2 eggs to Groceries"),
  not a whole record.
- Too many tools confuse small models: chat_llm sends only a search tool
  (`find_tools`) when there are more than a model can take.

## Check
The model guessed Tomás's address as tomas@pantry.com. What stopped it from
going out?

- The model noticed the mistake
- [x] The send asked first, and the form showed the address
- The email server rejected it

### Why
Chains multiply small errors: one wrong guess early ruins the result. Showing
the action's real form, filled in, lets a person catch it before it acts.

## Local vs cloud
Long chains are where small local models struggle most, and where cloud
models earn their cost. A good middle path: let a local model drive simple
one-step actions, and offer a cloud model for multi-step jobs.
