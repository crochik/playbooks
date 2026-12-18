---
id: explorer.6.3
path: explorer
unit: "6.3"
title: Plug in a server
level: intermediate
minutes: 10
runs_on: local
runs_in: app
summary: An MCP server is a plug for tools. Connect one, read what it offers, and see the model pick from it.
---

## Read
This lesson runs in Switchboard itself; I'll stay beside the app.

Apps used to build every tool themselves. MCP (Model Context Protocol) is a
shared plug: anyone can write a server that offers tools, and any app that
speaks MCP can connect to it. Servers can run on your computer or on the
internet.

## Predict
When a server connects, what does the model get to see about its tools?

- The server's code
- [x] Each tool's name, description and what to fill in
- Nothing until you click a tool

## Try it
Open: mcp.addDemo
Wait for: a server is connected

Switchboard has a small demo server built in. It's being added now, and
connects on its own.

## Try it
Open: settings.mcpServers
Wait for: nothing

This is the MCP servers panel. Open the demo server and read its tools:
the name and description of each is exactly what the model reads to
decide when to use it. Press Next when you've had a look.

## What happened
### If right
Right. Names, descriptions and the inputs each tool takes are all the
model gets. A good description is the difference between a tool that's
used well and one that's ignored.

### If wrong
The model sees each tool's name, description and the inputs it takes,
nothing more. A good description is the difference between a tool that's
used well and one that's ignored.

## Try it
Wait for: a reply

Back in a chat, ask for something the demo tool does, in your own words.
Its answer may arrive as an interactive card drawn by the server.

## Check
You find an MCP server online that promises to manage your files. What do
you check first?

- How many tools it has
- [x] Who made it, and which tools change things
- Whether its name sounds official

### Why
A server can do whatever its tools do, with whatever access you give it.
Use servers from people you trust, and keep approvals on for tools that
change things.

## Local vs cloud
A server works with any model, local or cloud. What it sends depends on
the server: a local server may keep everything on your computer, an
internet one sends what the model asks for to its owner.
