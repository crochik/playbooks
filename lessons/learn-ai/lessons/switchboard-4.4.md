---
id: switchboard.4.4
path: switchboard
unit: "4.4"
title: Decision models on your computer
level: advanced
minutes: 10
runs_on: local
runs_in: app
summary: Download a decision model that fits, and know what its licence lets you do with the results.
---

## Read
On a Mac, Windows or Linux computer, Switchboard can download decision
models and run them itself, free and offline. Three are offered:

- **Laya**, about 450 MB: tiny and fast, for short items and simple labels
- **Clef Flash**, about 7 GB: good on longer text and pictures
- **OpenJev**, about 20 GB: the best open quality, non-commercial use only

## Predict
You'll sort your company's support emails. Which can you use?

- Any of them; they're all free downloads
- [x] Laya or Clef Flash
- Only OpenJev, because it's the best

## Try it
Open: settings.models

On the AI providers page, open Decisions and download the decision model
it recommends for this computer. Read each one's licence line before you
choose.

## Try it
Open: goto.cases

Ask one of your cases about a couple of items again, and compare the
percentages with what you got before.

## What happened
### If right
Right. Laya and Clef Flash are Apache 2.0: use them and their results for
anything. OpenJev's licence forbids commercial use, results included.

### If wrong
Free to download isn't free to use for work. OpenJev's licence forbids
commercial use, results included; Laya and Clef Flash are Apache 2.0.

## Check
Laya keeps getting a long question wrong. What's the likely reason?

- It needs the internet
- [x] It's tiny, and cuts long questions and labels
- Decision models can't do long questions

### Why
Laya reads about 2,000 tokens at once and is weak without fine-tuning.
Shorten the question and labels, or move up to Clef Flash if you have the
memory.

## Local vs cloud
On your computer, decisions cost only memory and time, and your items stay
here. Hosted decision models need no download or memory, and bill per
item. Phones use the hosted ones or the chat model for now.
