---
id: switchboard.5.1
path: switchboard
unit: "5.1"
title: Response stats and the network log
level: advanced
minutes: 9
runs_on: local-cloud-optional
runs_in: app
summary: Read how long a reply took, how many tokens it used and what it cost, then see every request the app made.
---

## Read
Under the latest reply, Switchboard shows a stats line: how long it took,
how fast the words came, and how many tokens went in and out. Open it for
the parts: time to the first token, prefill (reading your chat) and
decode (writing the answer), and an estimated cost on paid models.

## Predict
You ask a follow-up in a long chat. Which number grows most?

- Output tokens, because the answer is longer
- [x] Input tokens, because the whole chat is sent again
- Neither; the app sends only the new message

## Try it
Wait for: 2 replies

Ask a question, then a short follow-up in the same chat. Open the stats
line under each reply and compare Input and Output.

## What happened
### If right
Right. The model reads the whole chat on every turn, so input grows with
each message even when your follow-up is three words. On a cloud model,
that's most of the bill.

### If wrong
Input grows most: every turn sends the whole chat again, so even a
three-word follow-up costs the full history. On a cloud model, that's
most of the bill.

## Try it
Open: goto.network

The Network page lists every HTTP request the app made, with headers and
bodies. Open the one for your last message. Keys are hidden.

## Check
You chat with a downloaded model and find no request for it on the
Network page. Why?

- The log is broken
- [x] It runs inside the app, so there's no request to log
- It sends requests in secret

### Why
A downloaded model runs in Switchboard itself, so your words never leave
as a request. Cloud models, MCP servers and model servers show up here,
which makes it a good place to check what leaves your device.

## Local vs cloud
On the device, stats show speed: prefill slows as the chat grows, so long
chats feel slower. On a cloud model the cost line matters more; it uses
list prices, so your bill can differ with caching or discounts.
