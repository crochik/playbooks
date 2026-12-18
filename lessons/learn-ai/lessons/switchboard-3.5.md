---
id: switchboard.3.5
path: switchboard
unit: "3.5"
title: Sign in to a server
level: advanced
minutes: 8
runs_on: local
runs_in: app
summary: Servers for your accounts ask you to sign in. See who gets what, and how to take it back.
---

## Read
A server that reaches one of your accounts, such as your calendar or a
work tool, needs to know it's you. Most ask you to sign in on the
service's own page, in your browser. Switchboard then gets a token that
lets it use that server for you.

## Predict
When you sign in to a server this way, who sees your password?

- Switchboard, which saves it for next time
- The model, so it can log in for you
- [x] Only the service's own sign-in page

## Try it
Open: settings.mcpServers

If you use a service that has an MCP server, add it with its address. A
server that needs it shows Needs sign-in; press Sign in and finish in the
browser. If you don't have one, read on: Next is on.

## What happened
### If right
Right. You type your password only on the service's page. Switchboard
receives a token, keeps it in your device's secure storage, and never
shows it to the model.

### If wrong
Neither Switchboard nor the model sees your password: you type it on the
service's own page. Switchboard receives a token, keeps it in your
device's secure storage, and never shows it to the model.

## Check
You want Switchboard to stop using your account on a server. What does
it?

- Delete the chat that used it
- [x] Remove the server, and revoke access on the service's website
- Ask the model to forget it

### Why
Removing the server drops the token from this device. Revoking on the
service ends it everywhere, even for a copy you forgot about.

## Read
What the model does with a signed-in server is still under the approvals
from lesson 3.2. Signing in lets tools act as you; approvals decide which
calls run without asking.

## Local vs cloud
Signing in works the same on every model. With a cloud model, what a tool
returns from your account goes to the provider as part of the chat, so
prefer a model on the device for private data.
