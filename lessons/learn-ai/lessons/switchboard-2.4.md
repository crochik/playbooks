---
id: switchboard.2.4
path: switchboard
unit: "2.4"
title: The command palette
level: intermediate
minutes: 6
runs_on: local
runs_in: app
summary: Reach any screen or action from the keyboard, and hand the rest to the model.
---

## Read
Press Cmd+K on a Mac (Ctrl+K elsewhere), or the search button at the top of the app,
to open the command palette. Type a few words of what you want: New chat,
MCP servers, dark theme, Learn. It finds actions by what they do, not only
by their names.

## Predict
You type "api key" in the palette. What comes up?

- Nothing; no action is called that
- [x] Models, where your keys go
- A chat asking the model about keys

## Try it
Open the palette and type "api key". Then try "dark mode", and something
you'd like to do, such as "organize my chats".

## What happened
### If right
Right. Each action carries words people use for it, so "api key" finds
Models even though the words aren't in its name.

### If wrong
The palette matches the words people use for an action, not only its name,
so "api key" finds Models, where your keys go.

## Read
When nothing fits, the palette offers to ask the model. The model can open
Switchboard's own screens too, but only places and settings: it can't
change a setting or send anything without you.

## Check
Why can the model open settings screens but not change settings?

- Models can't call tools
- [x] So it can show you where things are while you stay in charge
- Settings are too slow to change

### Why
Opening a screen is harmless and saves you a search. Changing what the app
does, or what it sends, stays your call.

## Local vs cloud
The palette's search runs on this device and needs no model. Asking the
model from the palette uses your chat model, with the usual cost and
privacy.
