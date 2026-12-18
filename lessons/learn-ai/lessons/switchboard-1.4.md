---
id: switchboard.1.4
path: switchboard
unit: "1.4"
title: Add a cloud model with your key
level: beginner
minutes: 8
runs_on: cloud-required
runs_in: app
summary: Connect OpenAI, Anthropic or Gemini with your own key, and see what each message costs.
---

## Read
Cloud models run on the provider's computers. Switchboard talks to them
with your own API key, which you create on the provider's website. You pay
the provider for what you use; Switchboard adds nothing.

Never paste a key into a chat message. Keys go only in the provider's
field on the AI providers page, which keeps them in your device's secure
storage.

## Predict
Who sees the messages you send to a cloud model?

- Nobody, it's encrypted end to end
- [x] The provider, under its terms for your key
- Switchboard's makers

## Try it
Open: settings.models
Wait for: a model is added

Choose Add a model, pick a cloud provider, paste your key and choose a
model from its live list.

## Try it
Wait for: a reply

Switch the chat to the new model and ask something. Under the reply, the
stats line shows the tokens it used and what that cost.

## What happened
### If right
Right. Your words go to the provider over an encrypted connection, and the
provider reads them to answer. Its terms for API keys say what it keeps.

### If wrong
The connection is encrypted on the way, but the provider reads your words
to answer them. Its terms for API keys say what it keeps.

## Check
Where should your API key go?

- In the first message, so the model knows it
- [x] Only in the provider's key field on the AI providers page
- In a project's instructions

### Why
Anything in a chat is sent to the model. The key field keeps it in your
device's secure storage and sends it only to its own provider.

## Local vs cloud
Use the cloud for hard questions, long documents and pictures. Keep a
model on the device for everyday and private things: you can switch per
chat.
