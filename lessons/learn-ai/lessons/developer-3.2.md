---
id: developer.3.2
path: developer
unit: "3.2"
title: Approvals and hints
level: intermediate
minutes: 12
runs_on: local
summary: Reading is safe, sending is not. Mark which tools act, and let a person say yes.
layout: notebook
tools: [documents, outbox]
documents: [files/dev/meeting-notes.md, files/dev/pantry-team.md]
setup:
  instructions: >-
    You help the user with their team's documents and email. Use
    search_documents and read_document to look things up, and send_email to
    email people.
    Read every document that bears on the request before you answer, and
    look up addresses in the documents (the team's are in pantry-team.md)
    instead of asking the user. Send only to full email addresses.
---

## Read
This model has a tool that acts: `send_email`. It's pretend (sent mail lands
in an outbox in this lesson), but your app's tools might delete, pay or
post. chat_llm decides per tool whether to ask the person first.

## Predict
You ask it to email the team a summary of the 2.3 plan. What happens before
the email goes?

- It sends straight away: you asked it to
- [x] The app asks you to approve the call, and shows what it will send
- The model asks you in the chat whether to send

## Try it
Wait for: a reply
Prompt: Email the whole team a three-line summary of the decision on offline editing.

Run Prompt 1. When the approval opens, read the To line and the body before
choosing.

## What happened
Watch: send_email

### If it did
It called `send_email`, and the app stopped to ask you. The searches ran
without asking: they only read. That difference comes from hints on each
tool's spec, not from the model.

### If it didn't
It didn't call `send_email` this time; small models sometimes answer in text
instead. Run Prompt 1 again. Notice that the searches ran without asking:
they only read.

## Read
Each tool says what kind it is, with the same hints MCP uses:

```dart
ToolSpec(name: 'search_documents', …, isReadOnly: true);   // runs unasked
ToolSpec(name: 'add_item', …, isDestructive: false);        // asks once
ToolSpec(name: 'send_email', …);                            // no hints: asks
```

With `ToolDefault.auto`, read-only tools run, additive ones ask with "Don't
ask again" ticked, and anything else asks every time. A person can override
any tool, and a project can too.

## Check
A tool deletes a shopping list, and its spec has no hints. What does
`ToolDefault.auto` do?

- Runs it: no hint means no danger
- [x] Asks every time, because no hints counts as destructive
- Refuses to offer it to the model

### Why
The MCP spec defaults `destructiveHint` to true, so a tool that says nothing
is treated as dangerous. Hints are a claim by whoever wrote the tool, which
is why approvals are the person's setting, never the model's.

## Local vs cloud
Approvals work the same on any model, and they matter more than the model's
quality: even the best cloud model can be tricked into a send (lesson 7.2).
With a cloud model, the email's text and the files it read go to the
provider before you approve anything.
