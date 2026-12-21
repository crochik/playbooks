---
id: developer.3.4
path: developer
unit: "3.4"
title: Connect and build an MCP server
level: intermediate
minutes: 10
runs_on: local
summary: MCP lets any server offer tools to any app. To the model they're just more tool definitions.
layout: notebook
tools: [documents]
documents: [files/dev/pantry-team.md]
---

## Read
The Model Context Protocol (MCP) is a standard way for a server to offer
tools, resources and prompts to any AI app. chat_llm is an MCP host: you add
a server's URL, and its tools appear next to your own.

```dart
McpServerConfig(
  id: 'docs',
  name: 'Docs',
  url: 'https://example.com/mcp',
  auth: McpAuthConfig.oauth(),     // sign-in when the server needs it
  toolDefault: ToolDefault.auto,  // approvals from the tools' hints
);
```

## Predict
How does the model tell an MCP server's tool from one your app wrote?

- MCP tools are sent in a special format
- [x] It can't: both arrive as a name, a description and a schema
- The model connects to the server itself

## Try it
Wait for: a reply
Prompt: List the tools you can use right now, with each one's exact name and what it does.

Run Prompt 1. The names have a prefix: the lesson's tool source is `lesson`,
so its tools are `lesson__search_documents` and `lesson__read_document`. MCP
tools get their server's id the same way, like `docs__search`.

## What happened
### If right
Right. The host turns every source into the same tool definitions, and runs
each call on the source that owns the name. The model never talks to the
server.

### If wrong
The model can't tell. The host turns every source into the same tool
definitions, and runs each call on the source that owns the name. The model
never talks to the server.

## Read
Building a server is small. In the official TypeScript SDK a tool is a few
lines; there are SDKs for Python, Kotlin, C# and more. Give tools hints
(`readOnlyHint`, `destructiveHint`) so hosts can set approvals sensibly.
chat_llm connects to servers over HTTP only, so a server runs as a web
service, locally or hosted. Switchboard's MCP servers page and its protocol
log show every message while you develop one.

## Check
A server you connected has 60 tools. What does that cost every request?

- Nothing until a tool is used
- [x] Every tool's definition goes in every request, using window and money
- Only the tool names are sent

### Why
Definitions are input tokens on every turn. chat_llm sends a `find_tools`
search instead when there are more tools than the model takes, and you can
switch a source off per chat, or set a single tool to Off.

## Local vs cloud
An MCP server can run anywhere, and its tools may reach the internet even
when the model is on the device: check what a server does with what it's
sent. Cloud models handle large tool lists better; small local models do
best with a handful.
