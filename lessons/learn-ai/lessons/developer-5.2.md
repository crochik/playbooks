---
id: developer.5.2
path: developer
unit: "5.2"
title: Ask a decision model
level: intermediate
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
layout: notebook
summary: System One models answer typed questions with probabilities, in one pass, and write no text.
---

## Read
A System One decision model reads the text once and answers typed questions
directly: yes or no with a probability, one label out of a list, a level on
a scale. It writes no text, so it's fast and cheap per answer. TypeSafe's Jev
is hosted; open ones like Laya (449 MB, Apache 2.0) run on a computer
through llama.cpp's server.

## Read
Every server takes the same request, so one client reaches them all:

```dart
final decide = decisionServiceFor(connection)!;   // a System One connection
final result = await decide.decide(const DecisionRequest(
  state: 'Third time asking. Where is my refund?',
  questions: {
    'refund': YesNoQuestion(instructions: 'Asking for money back?'),
    'tone': ChoiceQuestion(
        options: {'calm': null, 'annoyed': null, 'angry': null}),
    'urgency': ScoreQuestion(levels: ['low', 'medium', 'high']),
  },
));
final tone = result.answers['tone'] as ChoiceAnswer;   // tone.probabilities
```

## Predict
How many output tokens does that request use for its three answers?

- About as many as a chat model's short reply
- [x] Next to none: the answers are values, not text
- One per question

## Try it
Wait for: a reply
Prompt: For this message, answer three questions as JSON with keys refund (true or false), tone (calm, annoyed or angry) and urgency (low, medium or high). Message: "Third time asking. Where is my refund? I'm not waiting another week."

There's no decision model in this lesson, so for comparison run Prompt 1:
it asks this lesson's chat model for the same three answers.

## Look
Find the reply's tokens in the last request: a chat model wrote every
character of that JSON, one token at a time. A decision model returns the
same three answers as numbers, with a probability for every option.

## What happened
### If right
Right. A decision model scores the options instead of writing, so the cost
is almost all input, and a whole file of items runs quickly.

### If wrong
Next to none. A decision model scores the options instead of writing, so the
cost is almost all input, and a whole file of items runs quickly.

## Check
Your app tags 50,000 support emails a month by topic. Which fits best?

- A large cloud chat model, one call per email
- [x] A decision model, local or hosted, with a choice question
- The phone's built-in model

### Why
Fixed labels over many items is exactly the job: one pass per item, no text
to parse, probabilities you can threshold. Keep chat models for the cases
that need an explanation. To try a decision model without code,
Switchboard's Decisions lessons build a case and run it over a file.

## Local vs cloud
Laya runs free on a computer and keeps the text there, but is weaker on
subtle questions and items must fit 2K tokens. Jev in the cloud handles
large files and images and bills per input token; the text goes to TypeSafe
in the US. OpenJev is the strongest open one but non-commercial only (CC
BY-NC), answers included.
