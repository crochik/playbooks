---
id: switchboard.4.2
path: switchboard
unit: "4.2"
title: Build a case
level: intermediate
minutes: 10
runs_on: local-cloud-optional
runs_in: app
summary: Write your own questions, with the right kind of answer for each, and test them on one item.
---

## Read
A case is a set of questions asked about each item. Each question is one
of three kinds:

- **Yes or no**: is a refund asked for?
- **Choice**: one label from a list, such as billing, bug or other
- **Scale**: one level from lowest to highest, such as low, normal, high

Each question becomes a column in the results.

## Predict
You want to know how angry each customer review is. Which kind of
question fits?

- Yes or no: angry or not
- Choice: angry, happy, sad
- [x] Scale: calm, annoyed, angry, furious

## Try it
Open: cases.new
Wait for: a case is created

Start from Blank case. Give it a name and a context, such as "These are
reviews of a coffee shop". Add a Scale question, "How angry is the
writer?", with levels from calm to furious, lowest first. Add a Choice
question, "What is it about?", with a few topics.

## Try it
Type a review into the box at the bottom and press Ask. Try two or three
that should land at different levels.

## What happened
### If right
Right. A scale knows its levels are in order, so "annoyed" sits between
"calm" and "angry", and you can sort reviews by it. Choice labels have no
order.

### If wrong
Anger comes in degrees, so a Scale fits: its levels are in order, and you
can sort by them. Choice labels have no order, and yes or no loses the
degrees.

## Read
A label can carry a description after a colon, such as "high: needs
action today". Decision models read it, and short, distinct descriptions
make their answers sharper. Use Duplicate the case to try a variant
without losing the one that works.

## Local vs cloud
Small decision models on the device do best with short questions and few
labels; they cut long ones. Hosted ones handle more labels and longer
items, and charge for every item and question.
