# Recommended MCP servers

`servers.json` is the **Recommended** list in Switchboard's Browse MCP servers
view. It is short on purpose: a few servers we would point a friend to, rather
than everything that exists. The app reads it from the `stable` branch, and
falls back to the copy bundled with the app when offline.

## What gets in

- **Run by the company behind the service.** The address comes from the
  vendor's own documentation (linked as `docs`), or from the vendor's own
  domain-verified entry in the official MCP Registry.
- **Hosted over HTTP.** Switchboard connects to remote (Streamable HTTP)
  servers only, so packages that run on your computer are left out.
- **Works with a standard client.** Sign-in has to be ordinary OAuth that any
  app can use, or a key you paste. Servers that only let approved apps sign in
  are left out, or start with a key when they offer one.
- **Useful to many people,** and grouped on a shelf (`categories`).

## Each entry

| Field | Meaning |
|---|---|
| `id` | Stable id, never reused. |
| `name`, `description`, `publisher` | What the app shows. `publisher` is the vendor's domain. |
| `categories` | Shelf ids from the top of the file. The first is the main one. |
| `url` | The Streamable HTTP endpoint. |
| `access` | The ways in, the usual one first: `anonymous` (no sign-in), `signIn` (OAuth in the browser), `key` (a key you paste). |
| `key` | `header` (default `Authorization`, sent as `Bearer <key>`), `url` where keys are made, an optional `description`. |
| `pricing` | `free` (no account needed), `freePlan` (needs an account; there is a free plan), `paid`. |
| `website`, `docs` | The vendor's site and the page the entry was checked against. |
| `note` | Anything worth knowing before adding it. |

`format` is bumped only when an app would misread the file; older apps then
keep their bundled copy.

## Left out for now (2026-12-19)

- **Brave Search, Perplexity:** no hosted server; their official servers run
  locally.
- **Figma:** the hosted server only lets apps on Figma's allowlist sign in.
- **Asana:** sign-in refuses some apps' redirect addresses.
- **Google Maps (Grounding Lite):** needs a Google Cloud project set up first.

## Changing the list

Open a pull request against `main` with the vendor's documentation linked.
Keep the copy in the app (`example/assets/mcp/servers.json` in chat_llm) in
step, then move `stable` up to publish.
