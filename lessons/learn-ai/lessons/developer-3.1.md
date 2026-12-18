---
id: developer.3.1
path: developer
unit: "3.1"
title: Write a tool
level: intermediate
minutes: 12
runs_on: local
summary: A tool is a name, a description and a schema. The model asks for it; your code runs it.
layout: notebook
tools: [documents]
documents: [files/dev/meeting-notes.md, files/dev/pantry-team.md]
setup:
  instructions: >-
    You help the user with their team's documents. Use the tools to look
    things up instead of guessing.
---

## Read
This lesson's model has two tools, `search_documents` and `read_document`,
written the way you'd write one in your app:

```dart
AppTool(
  spec: const ToolSpec(
    name: 'read_document',
    description: "Read one of the user's documents in full, by name.",
    inputSchema: {'type': 'object', 'required': ['name'],
      'properties': {'name': {'type': 'string'}}},
    isReadOnly: true,
  ),
  run: (c) async => ToolResult(callId: c.call.id, name: c.call.name,
      content: docs[c.call.arguments['name']] ?? 'No such document.'),
)
```

## Predict
When the model "uses" `read_document`, who reads the file?

- The model opens the file itself
- [x] The app runs the tool and sends the text back to the model
- The operating system reads it for the model

## Try it
Wait for: a reply
Prompt: When is Pantry 2.3 due, and what happens if the sync library isn't ready in time?

Run Prompt 1, then open the tool lines under the reply: each shows the
arguments the model chose and what your code returned.

## What happened
### If right
Right. The model can only write text, and a tool call is text in a set
shape: a name and arguments. `ChatController` runs it, adds the result to
the conversation, and calls the model again.

### If wrong
The app reads it. The model can only write text; a tool call is a name and
arguments in a set shape. `ChatController` runs it, adds the result to the
conversation, and calls the model again.

## Look
Find the request after the tool call: it ends with the model's call and the
tool's result. One question took two or more requests, and the whole file
went in as ordinary text.

## Try it
Wait for: a reply
Prompt: What's 17 times 23?

Run Prompt 2. No tool fits, so a good model answers without one. Small
models sometimes search anyway: a tool's description is how it decides.

## Read
The description is the part you tune most. Say what the tool is for, what
it returns, and when not to use it. Keep arguments few and named plainly.
Return errors as results (`isError: true`) instead of throwing, so the model
can recover: "No such document. There are: a.md, b.md" lets it try again.

## Check
Your `read_document` tool throws when the name is wrong, and the whole
reply fails. What's the better design?

- Catch the error and show a dialog
- [x] Return an error result that lists the valid names
- Remove the argument and always return every document

### Why
An error the model can read is one it can fix on the next call. chat_llm
sends an error result back like any other, and the loop goes on (up to
`maxToolIterations`, 8 by default).

## Local vs cloud
Tool calling runs the same way on a downloaded Gemma 4 and on a cloud model.
Small models pick the wrong tool or the wrong arguments more often, so test
yours on them. Whatever the model, the file's text is in the request: with a
cloud model, every tool result goes to the provider.
