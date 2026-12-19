---
id: developer.2.3
path: developer
unit: "2.3"
title: When the cloud earns it
level: intermediate
minutes: 12
runs_on: local-cloud-optional
requires: { tools: none, context: 4K }
setup:
  model: current
summary: The same hard tasks on a local and a cloud model, with the cost and the privacy side by side.
---

## Read
Cloud models are far larger than anything a phone can run: more knowledge,
windows of 200K tokens or more, and better at long chains of steps. You pay
per token, the words go to the provider, and nothing works offline.

This lesson starts on the model you use now. If you have a cloud model,
switch to it in the chat's model menu when the step says so. The app shows
the cost before anything is charged.

## Predict
Which task will show the biggest gap between a small local model and a large
cloud one?

- Fixing the grammar of one sentence
- [x] A puzzle that needs several steps of reasoning
- Translating "good morning" into Spanish

## Try it
Wait for: a reply
Prompt: A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. A shop sells 7 balls and 3 bats. How much money does it take in? Show your steps.

Send: "A bat and a ball cost $1.10 together. The bat costs $1.00 more than
the ball. A shop sells 7 balls and 3 bats. How much money does it take in?
Show your steps." (The ball is $0.05 and the bat $1.05, so $3.50.)

## Try it
Wait for: a reply
Prompt: A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. A shop sells 7 balls and 3 bats. How much money does it take in? Show your steps.

Switch the chat to another model (a cloud one if you have it) and send the
same puzzle. Without another model, send it again: a small model often
changes its answer between tries.

## What happened
### If right
Right. One-step jobs come out about the same everywhere. Multi-step
reasoning is where size, and thinking models, make the difference.

### If wrong
The puzzle shows the gap: one-step jobs come out about the same everywhere,
but multi-step reasoning is where size, and thinking models, pull ahead.

## Look
Each request names the model it went to. On a cloud model this request is
billed: input tokens and output tokens, the steps included. On this device
the same request was free.

## Read
A rule of thumb for each feature:

| Feature | Built-in | Downloaded | Cloud |
| --- | --- | --- | --- |
| Short rewrite, label, summary | good | good | overkill |
| Search the user's files with tools | no tools on some | good | good |
| Long documents, many tools | too small | limited | best |
| Multi-step reasoning, recent facts | weak | fair | best |

And where the words go: built-in and downloaded keep them on the device;
cloud sends them to the provider, under its data terms. Say which one a
feature uses, in your app's privacy notes.

## Check
Your app drafts replies to customer emails, which contain names and
addresses. A cloud model writes better drafts. What should you do?

- Always use the cloud: quality matters most
- [x] Let the user choose, say what leaves the device, and default to local where it's good enough
- Never use the cloud for anything

### Why
It's the user's data and often the user's money. A good app works locally
first, says plainly what a cloud model would see and cost, and lets people
opt in, with their own key if they want (next lesson).

## Local vs cloud
On a cloud model this lesson cost a fraction of a cent, and the puzzle text
went to the provider. A local model paid nothing and kept it on the device,
but may have got the sum wrong. Pay for the cloud where errors are costly
and the data may leave the device.
