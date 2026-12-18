---
id: developer.7.1
path: developer
unit: "7.1"
title: One model shared by your apps
level: advanced
minutes: 8
runs_on: local
summary: Model files are gigabytes. Download once per device and share them between apps where the OS allows.
---

## Read
A downloaded model is 1 to 4 GB on a phone. If three apps each download
their own Gemma 4, the user has spent most of that storage on copies, and
had to wait three times. `chat_llm_model_store` keeps one folder of models
that other apps can reach.

## Predict
On which platform can another app use a model your app downloaded, without
copying it?

- Only iOS
- [x] Android, Windows and Linux readily; iOS and macOS only through the Files app or an App Group
- None: sandboxes forbid it

## Read
How each platform shares:

- Android: the store is a read-only document provider. Another app picks
  the model in the system file picker and reads it in place: no copy, no
  storage permission.
- Windows and Linux: an ordinary folder in the user's documents.
- iOS and macOS: apps from the same developer share an App Group; others
  only through the Files app, opening the file in place.
- Web: downloads stay inside the app.

## Read
A connection stores a reference, not a path, because a shared file resolves
to a handle that lasts only as long as the process. The backend resolves it
when it loads the model:

```dart
gemmaServiceFactory(
  resolveModel: (reference) async {
    final r = await ModelStore.instance.resolve(reference);
    return ResolvedGemmaModel(path: r.path, name: r.name);
  },
);
```

## Check
Your app finds a shared Gemma 4 E2B from another app. What should it check
before using it?

- Nothing: a model is a model
- [x] That it meets the feature's needs (tools, window), and that it still resolves after a restart
- That the other app is running

### Why
A shared file can be any model, and the other app can delete it. Check
requirements the same way as for a download, and fall back to offering a
download when the reference no longer resolves.

## Local vs cloud
Sharing makes local models cheaper to adopt: the second app that uses one
costs the user nothing to download. A cloud model needs no download at all,
but every request costs money and sends the words away.
