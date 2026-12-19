---
id: switchboard.3.4
path: switchboard
unit: "3.4"
title: Apps inside the chat
level: intermediate
minutes: 7
runs_on: local
runs_in: app
summary: A server can answer with a small interactive app. See what it can and can't do.
---

## Read
Some MCP servers answer with more than text: a small app drawn right in
the chat, such as a chart, a form or a picker. These are MCP Apps. The
demo server from lesson 3.1 has one: a colour palette.

## Predict
An app in the chat comes from a server you connected. What can it reach?

- Everything in Switchboard, like any part of the app
- [x] Only its own card, and the tools of the server that sent it
- Your files, once you click it

## Try it
Open: mcp.addDemo
Wait for: a reply

If the demo server isn't connected yet, it is now. Ask for colours, such
as "Give me a palette for a beach café website".

## Try it
Press the palette's shuffle button, then use the card's full-screen
button, and collapse it again.

## What happened
### If right
Right. The app runs in a sealed frame. It can draw in its card and ask its
own server's tools to run, as shuffle just did, but nothing else in the
app.

### If wrong
The app runs in a sealed frame: it can draw in its card and call its own
server's tools, as shuffle just did, and nothing else.

## Read
Only the newest app in a chat stays open, to keep long chats light. When
you reopen a chat later, its apps start collapsed and load only when you
expand one.

## Local vs cloud
The app runs on your device whatever the model. What the model sees is the
tool's result as text, so a small model on the device can drive an app as
well as a cloud one can pick when to show it.
