---
id: switchboard.3.1
path: switchboard
unit: "3.1"
title: Connect an MCP server
level: intermediate
minutes: 8
runs_on: local
runs_in: app
summary: Give the model new tools from a server, and see a tool answer with a view of its own.
---

## Read
An MCP server gives the model tools: searching a service, reading files,
making changes. Switchboard connects to servers on your computer or the
internet. This lesson adds a demo server that lives inside the app.

## Predict
Once the server is connected, how does the model use its tools?

- [x] It decides to call one when your question needs it
- You have to type the tool's name
- It runs every tool on each message

## Try it
Open: mcp.addDemo
Wait for: a server is connected

The demo server is added and connects on its own.

## Try it
Wait for: a reply

Ask something its tool can answer; the server panel lists its tools. The
answer may arrive as an interactive card, drawn by the server.

## What happened
### If right
Right. The model sees the tool's name and description, and calls it when it
fits. The app runs the call, and asks you first for anything that changes
things.

### If wrong
The model picks tools itself, from their names and descriptions, when your
question needs one. The app runs the call, and asks you first for anything
that changes things.

## Local vs cloud
Small models on the device handle a few tools well; with dozens, Switchboard
suggests the likely ones. Cloud models juggle many tools at once.
