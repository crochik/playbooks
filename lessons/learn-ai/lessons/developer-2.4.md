---
id: developer.2.4
path: developer
unit: "2.4"
title: Pick per feature, with a fallback
level: intermediate
minutes: 8
runs_on: local
requires: { tools: none, context: 4K }
summary: Decide per feature what a model must do, fall back gracefully, and let users bring their own key.
---

## Read
You've seen what each kind of model handles. An app rarely needs one choice
for everything: a "friendlier tone" button and a research assistant have
different floors. State each feature's floor in code, then pick the best
model the device has that meets it.

```dart
const rewrite = ModelRequirements();   // anything that writes text
const assistant = ModelRequirements(
    tools: ModelToolSupport.basic, minContextTokens: 16384);
```

## Predict
The user's phone has only the built-in model, which can't call tools. They
open your research assistant. What should happen?

- Run it anyway; the model will manage without tools
- Show an error
- [x] Explain what it needs and offer a download or a cloud model, with the cost

## Read
Asking first is what keeps trust. Requirements tell you what's missing
(`requirements.unmet(capabilities)` gives phrases like "no tools" or "4K
context"), and the model store suggests models that meet them. A paid option
should always say what it costs before it runs.

## Read
Letting users bring their own key is the cheapest way to offer the cloud:
you ship no server and pay nothing, and the key stays on their device.
chat_llm splits keys out of the saved settings into a `SecretStore` you
back with the platform's secure storage (Keychain, Keystore, DPAPI):

```dart
ChatStackConfig(
  store: SecretVaultStore(
    config: FileChatLlmStore(File('$support/chat.json')),
    secrets: MyKeychainSecretStore(),   // flutter_secure_storage, ~30 lines
  ),
);
```

Never send a user's key to your own server, and never log it.

## Check
Which plan is best for an app with a rewrite button and a document
assistant?

- Cloud for both, with your company's key in the app
- [x] Built-in model for rewrites; a downloaded tool model for the assistant, with an optional cloud model on the user's own key
- The biggest downloaded model for everything

### Why
Each feature gets the smallest model that does it well. A key shipped inside
an app can be extracted and abused, so cloud access goes through the user's
own key or your own server, never an embedded one.

## Local vs cloud
The cheapest model that meets a feature's floor is usually local and free.
Offer the cloud as an upgrade the user chooses, with the cost shown and the
data terms named.
