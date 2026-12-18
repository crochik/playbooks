---
id: switchboard.4.3
path: switchboard
unit: "4.3"
title: Run a case over a file
level: intermediate
minutes: 10
runs_on: local-cloud-optional
runs_in: app
summary: Ask the same questions about every line, paragraph or row of a file, then check the unsure ones.
---

## Read
A case is most useful on many items at once. Run on a file splits a file
into items and asks every question about each, into a table you can sort,
save and export as CSV.

What counts as one item is set in the case: a line, a paragraph, a
section under a heading, a row of a spreadsheet, or a picture.

## Predict
You run a case over 500 support emails. What should you read by hand?

- All 500, to be safe
- [x] The ones it's least sure about
- None; the model is always right

## Try it
Open: goto.cases

Make a small file to try it on: a text file with ten short messages, one
per line, or a CSV with a column of them. Open one of your cases, set One
item is a to match, and choose Run on a file.

## Try it
Check the count of items it found before you run them all. If they look
cut in the wrong places, cancel and change what one item is. Then run.

## What happened
### If right
Right. Answers less sure than the review line are flagged for you. You
check the few that need a person, not all 500.

### If wrong
Read the unsure ones. Answers below the review line are flagged, so you
check the few that need a person and trust the rest on average.

## Check
Your file is a spreadsheet with columns Name, Email and Message. What do
you set so only the message is judged?

- Nothing; it reads everything
- [x] Columns to judge: Message
- Delete the other columns first

### Why
Columns to judge sends only those columns; the others are kept in the
results beside the answers, so you can still see who wrote what.

## Local vs cloud
On a decision model on your computer, a file of thousands costs nothing
but time, and stays here. A hosted one is faster on big files, but bills
every item and sends each to the provider. Switchboard shows the input
size before you run.
