---
id: developer.1.4
path: developer
unit: "1.4"
title: Swap backends in one line
level: beginner
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: The same code talks to the built-in model, a downloaded one or a cloud API. Only the connection changes.
---

## Read
In chat_llm a model is reached through an `LlmConnection`: a provider, a
model, and a key or endpoint when it needs one. A factory turns a connection
into an `LlmService`, and nothing above that knows which vendor answers.

```dart
final cloud = LlmConnection(id: 'claude', name: 'Claude',
    provider: LlmProvider.anthropic, model: 'claude-sonnet-5-5', apiKey: key);
final local = LlmConnection(id: 'ollama', name: 'Llama (local)',
    provider: LlmProvider.openai, model: 'llama3.1',
    baseUrl: 'http://localhost:11434/v1');
```

## Predict
To move a feature from a cloud model to Ollama on the user's computer, what
do you change?

- The chat code and the message format
- [x] Only the connection
- The tool definitions, because each vendor's differ

## Read
Right or wrong, here's why: Ollama, LM Studio and llama.cpp's server speak the
OpenAI chat format, so they need only a `baseUrl`. On-device backends come as
opt-in packages you put in front of the default factory:

```dart
ChatStackConfig(
  serviceFactory: localAiServiceFactory(            // chat_llm_local_ai
      fallback: gemmaServiceFactory()),            // chat_llm_gemma
  connectionDiscovery: [localAiConnectionDiscovery()],
);
```

Discovery adds the built-in model by itself, wherever the device has one.

## Try it
Wait for: a reply
Prompt: In two sentences, what is a hash map?

Send "In two sentences, what is a hash map?" and note the answer.

## Try it
Wait for: a reply
Prompt: In two sentences, what is a hash map?

If you have another model, pick it in the chat's model menu at the top, then
send the same question. If not, send it again and see the same model answer
in other words.

## Look
Each request names the model it went to. The messages are the same list
either way: the factory picked a service, and each service translated that
list into its vendor's format.

## Check
Your users can pick any model, including one that can't call tools. What
keeps your feature from breaking?

- Nothing: every model calls tools
- [x] Check `service.supportsTools`, and offer the feature only where it's true
- Catch the error and retry

### Why
Backends say what they can do. Android's built-in model is text in, text
out, so it reports `supportsTools` false, and `ChatController` stops offering
tools to it instead of letting it invent calls nothing will run. Picture and
file support is in `attachmentSupport` the same way.

## Local vs cloud
Swapping is one line, but the results aren't the same: a cloud model knows
more and follows longer instructions; a local one is free, works offline, and
keeps the words on the device. Unit 2 compares them task by task.
