# Playbooks

Official playbooks for AI Switchboard. A playbook is a small program for an AI
assistant, written as plain sentences in markdown: it asks you for what it
needs, uses the app's tools, has a model write where writing is needed, checks
its own work, and shows a result you can copy, save or send to a chat.

Switchboard shows these on its **Official** shelf, and the lessons in Learn
and on the **Learn** shelf. It checks this repository for new and updated
ones, so they arrive without an app update. To try one,
open Playbooks in Switchboard and run it, or use Make a copy to change it.

## What's here

- `playbooks/<name>.md`: the playbook.
- `playbooks/<name>.lock`: how each step was read when it was prepared, so it
  runs the same way every time.
- `lessons/<pack>/`: a pack of Learn lessons: a `README.md` with the
  outline, `lessons/*.md` and the `files/` they work on. A lesson is a
  playbook with teaching steps (Predict, Try it, What happened, …), shown one
  at a time beside a practice chat. `lessons/FORMAT.md` describes the format.
- `mcp/servers.json`: the Recommended MCP servers in Switchboard's Browse
  servers view, by category, with what each costs and how it signs in.
  `mcp/README.md` says what gets in.
- `index.json`: the list the app reads, with a hash of each file. It is
  generated; don't edit it by hand.

## Adding or changing a playbook or a lesson

Anyone can contribute: see [CONTRIBUTING.md](CONTRIBUTING.md). Open a pull
request against `main`. A quick check runs on each pull request; a
maintainer runs the full checks and regenerates `index.json`. Apps read the
`stable` branch, which is moved up to `main` to publish.

## Licence

The playbooks and lessons are licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/):
you can copy and adapt them, with credit.
