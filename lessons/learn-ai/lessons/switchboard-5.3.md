---
id: switchboard.5.3
path: switchboard
unit: "5.3"
title: "Your own model servers: llama.cpp and MLX"
level: advanced
minutes: 10
runs_on: local
runs_in: app
summary: The same model comes in different file formats for different engines. Pick the one this computer runs best.
---

## Read
A downloaded model runs on an engine, and each engine wants its own file
format:

- **LiteRT**: Google's engine, on phones and computers
- **llama.cpp (GGUF)**: the widest choice of open models; Switchboard
  runs its own llama.cpp server on Mac, Windows and Linux
- **MLX**: Apple's engine, on Apple silicon Macs, iPhones and iPads

You can also connect a llama.cpp server, Ollama or LM Studio you run
yourself.

## Predict
On an Apple silicon Mac, the same model is offered as LiteRT, GGUF and
MLX. Does the format change the answers?

- Yes, each format is a different model
- [x] Barely; it changes speed, memory and what's supported
- No, and it doesn't change anything else either

## Try it
Open: settings.models
Wait for: a model is added

Add a downloaded model. When the list offers more than one format, read
what each says and take the one it recommends for this computer.

## Try it
Wait for: a reply

Chat with it, then open Edit connection, under Advanced: window size,
tool calling, sampling. These are the engine's settings for this model.

## What happened
### If right
Right. It's the same weights packed for a different engine. Speed, memory
use, the longest window and tool support can differ; the knowledge
doesn't.

### If wrong
The formats hold the same model packed for different engines. Speed,
memory use, the longest window and tool support differ; the knowledge
doesn't.

## Check
You already run Ollama with models you like. What's the quickest way to
use them here?

- Download them again in Switchboard
- [x] Add a connection to your Ollama server
- Copy the files into Switchboard's folder

### Why
Switchboard talks to a model server you run over its local address, so
nothing downloads twice.

## Local vs cloud
Every engine here is free and keeps your words on this computer. A
server you run on another machine is private as far as your network is;
cloud models trade that for size and speed.
