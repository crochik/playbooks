---
id: switchboard.5.5
path: switchboard
unit: "5.5"
title: Share models between apps
level: advanced
minutes: 8
runs_on: local
runs_in: app
summary: Let other apps on this computer, or your network, use the models Switchboard downloaded.
---

## Read
A model you downloaded is a few gigabytes. Other AI apps on the same
computer would download it again. Instead, Switchboard can share its GGUF
models as a local server that speaks the same API as OpenAI's, which most
AI apps can connect to.

## Predict
You turn sharing on for this computer only. Who can use your models?

- Anyone on the internet
- [x] Apps on this computer that have the key
- Every device on your wifi

## Try it
Open: settings.shareModels

Turn sharing on for this computer. Note the address and the key; another
app adds a "llama.cpp server" or OpenAI-compatible connection with them.

## What happened
### If right
Right. "On this computer" listens only to this machine, and each request
needs the key. Sharing with your network is a separate choice.

### If wrong
Only apps on this computer that have the key. Sharing with your network
is a separate switch, and the internet can't reach it either way.

## Check
Two apps ask for different models at the same moment. What happens?

- Both load at once
- [x] One waits: one model runs at a time, to save memory
- The second app gets the first app's model

### Why
Each model takes gigabytes, so the shared server runs one at a time and
asks the other app to try again when it's busy.

## Local vs cloud
Shared models are free, and the words go only between apps on your
computer or network. Make a new key when you stop trusting an app that
has it.
