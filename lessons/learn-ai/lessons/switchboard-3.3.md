---
id: switchboard.3.3
path: switchboard
unit: "3.3"
title: "Hundreds of tools: search and suggestions"
level: advanced
minutes: 9
runs_on: local
runs_in: app
summary: Why a small model can't take every tool at once, and how Switchboard finds the ones a message needs.
---

## Read
Every tool the model can call is described in each request: its name,
what it does, and what it takes. One busy server can bring a hundred
tools, and their descriptions alone can fill a small model's window.

## Predict
You connect servers with 150 tools and chat with a small model on the
device. What does Switchboard send it?

- All 150 tools; the model sorts it out
- [x] A few likely tools, plus a way to search for the rest
- No tools; small models can't use them

## Try it
Open: settings.mcpServers

Look at how many tools your servers bring. If you only have the demo
server, that's fine: the idea is the same at any size.

## Try it
Wait for: a reply

In a chat on a small model, open the tools panel from the ⋯ menu and type
a few words in its search field. Matches are tagged "by words" or "by
meaning". Then ask the model something one of your tools can answer.

## What happened
### If right
Right. When the tools don't fit, Switchboard sends the ones that best
match your message, plus find_tools to list the rest by name. The model
can ask for any tool it finds there.

### If wrong
A small model gets a few likely tools, picked for each message, plus
find_tools to search the rest. Sending all of them would leave no room
for the chat.

## Read
How Switchboard picks those tools is a job on the AI providers page: Tool
suggestions. Words only needs no model; a small embedding model on the
device matches by meaning, so "how much did I spend" finds a tool called
list_transactions.

If a tool must always be there, choose Always send on it in the servers
panel.

## Check
The model keeps answering without a tool you know it needs. What helps
most?

- Connect more servers
- [x] Ask in words close to the tool's description, or mark it Always send
- Turn the temperature up

### Why
The pick is a match between your message and each tool's description.
Closer words make a better match; Always send skips the guess.

## Local vs cloud
Cloud models take many more tools at once; Switchboard still defers the
largest sets for them, because every tool description is billed as input
on every turn.
