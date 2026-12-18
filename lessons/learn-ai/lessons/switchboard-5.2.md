---
id: switchboard.5.2
path: switchboard
unit: "5.2"
title: The MCP console and protocol log
level: advanced
minutes: 10
runs_on: local
runs_in: app
summary: Call a server's tools by hand, without a model, and read what the server sends back.
---

## Read
When a tool misbehaves, is it the model or the server? The MCP console
answers that. It lists each server's tools, resources and prompts, and
lets you send a request by hand, with no model involved.

## Predict
You call a tool by hand in the console and it works. In chat, the model
gets an error from it. Where's the problem most likely?

- The server is down
- [x] The arguments the model sent
- The console uses a different server

## Try it
Open: mcp.addDemo

Skip this if the demo server is already there.

## Try it
Open: goto.mcp

Pick the demo server's show_palette tool. Fill in its arguments in the
form, send it, and read the response. Then switch the form to raw JSON
and send something wrong on purpose, such as a missing field.

## What happened
### If right
Right. If a call works by hand, the server is fine, so look at what the
model sent: open the tool line in the chat to see its request.

### If wrong
A call that works by hand clears the server. Look at the arguments the
model sent instead: open the tool line in the chat to see its request.

## Try it
Open: mcp.activity

MCP activity shows what servers sent on their own: log lines, progress and
notices that a list changed.

## Local vs cloud
The console sends nothing to any model, so it's free whatever your setup.
A server on the internet still sees every request you send it, by hand or
by model.
