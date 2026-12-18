---
id: explorer.2.4
path: explorer
unit: "2.4"
title: Who sees your words
level: beginner
minutes: 7
runs_on: local
requires: { tools: none, context: 4K }
summary: Follow a message from your keyboard to the model, and see who could read it on the way.
---

## Predict
You send a message to a model running on this device. Where does it go?

- To the model maker's servers, briefly
- [x] Nowhere: the app hands it to the model on this device
- To the app's makers, for safety checks

## Try it
Prompt: Suggest a name for a grey cat.
Wait for: a reply

Send something ordinary, like: Suggest a name for a grey cat.

## Look
This is the full request, exactly as the model got it. On this device
there is no network in between: the app hands it over in memory. With a
cloud model, this same text travels over the internet to the provider.

## What happened
### If right
Right. A model on the device needs no server, so the words stay here.

### If wrong
It stays here. A model on the device needs no server, so the app hands the
words over in memory and nothing leaves.

## Read
With a cloud model, the provider receives every request: your message, the
whole chat so far, and anything the app adds, like files you attach or
tool results. What it keeps depends on its terms for API keys. Many keep
requests for a few weeks to check for abuse, and don't train on them;
consumer apps often have different rules than API keys. Read the
provider's data page before sending anything private.

## Check
You want help with a letter about a health problem. What's the most
private choice?

- A cloud model, because the connection is encrypted
- [x] A model on this device
- Any model, if you delete the chat after

### Why
Encryption protects the trip, not the destination: the provider reads your
words to answer. Deleting the chat here doesn't delete the provider's
copy. A model on the device never sends them.

## Local vs cloud
Use a model on the device for anything private: health, money, other
people's details. Use the cloud when the task needs it and you're fine
with the provider seeing it under its terms.
