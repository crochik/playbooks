---
id: developer.4.3
path: developer
unit: "4.3"
title: An eval for your tools
level: advanced
minutes: 15
runs_on: local
summary: One good run proves little. Run the same requests many times and count what the model got right.
layout: notebook
tools: [documents]
documents: [files/dev/meeting-notes.md, files/dev/pantry-team.md]
setup:
  instructions: >-
    You help the user with their team's documents. Use search_documents and
    read_document to look things up.
---

## Read
You changed a tool's description, or switched to a smaller model. Is it
better or worse? Trying it once in a chat can't tell you: the model varies
between runs. An eval is a fixed list of requests, each run in a fresh chat,
scored by code.

## Predict
You run the same request five times on a small local model. How many runs
will call the right tool with the right arguments?

- All five: same input, same output
- [x] Most, but likely not all
- About half: it's random

## Try it
Wait for: a reply
Prompt: What is Tomás's email address?

Run Prompt 1 three times. For each run, note whether it read the team file
and whether the answer is `tomas@pantry.example`.

## What happened
Watch: read_document mentioning pantry-team

### If it did
It read the team file at least once. Did every run? Small differences in the
first token a model picks send runs down different paths, which is why one
run proves little.

### If it didn't
It never read the team file; maybe it searched and answered from the
snippet, or guessed. That's a finding: an eval would score it as a miss, and
a clearer tool description is the first thing to try.

## Try it
Wait for: a reply
Prompt: When was the cookie bug fixed, and what caused it?

Run Prompt 2 three times as well. Mark each answer right only if it says the
bug was a config change to 24-hour sessions, fixed in the week of
January 27.

## Read
The same thing, in code. chat_llm's Switchboard ships one
(`example/lib/src/eval/tool_eval.dart`): each case is a request, the tool
that should run, and a check on its arguments.

```dart
const cases = [
  ToolEvalCase('email', "What is Tomás's email address?",
      'lesson__read_document',
      check: _namesTeamFile, about: 'reads pantry-team.md'),
];
```

Run every case in a fresh chat, against each model you offer, and keep the
results in a file you check in. Then a change that drops the score shows up
before your users find it.

## Check
After a prompt change, your eval goes from 17 of 20 to 18 of 20. What can
you conclude?

- The change helped
- [x] Not much yet: one case is within run-to-run noise
- The eval is broken

### Why
With 20 cases, one either way is noise. Run each case several times, or add
cases, before trusting a small difference. A big drop, or a case that always
fails, is the signal to act on.

## Local vs cloud
Evals cost nothing to run on local models, so run them often. On a cloud
model each run is billed; a 20-case eval is usually cents, and worth it
before you change models in production.
