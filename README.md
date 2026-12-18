# Playbooks

Official playbooks for AI Switchboard. A playbook is a small program for an AI
assistant, written as plain sentences in markdown: it asks you for what it
needs, uses the app's tools, has a model write where writing is needed, checks
its own work, and shows a result you can copy, save or send to a chat.

Switchboard shows these on its **Official** shelf and checks this repository
for new and updated ones, so they arrive without an app update. To try one,
open Playbooks in Switchboard and run it, or use Make a copy to change it.

## What's here

- `playbooks/<name>.md`: the playbook.
- `playbooks/<name>.lock`: how each step was read when it was prepared, so it
  runs the same way every time.
- `index.json`: the list the app reads, with a hash of each file. It is
  generated; don't edit it by hand.

## Adding or changing a playbook

Open a pull request against `main`. Before it merges, the playbooks are
checked and `index.json` is regenerated. Apps read the `stable` branch, which
is moved up to `main` to publish.

## Licence

The playbooks are licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/):
you can copy and adapt them, with credit.
