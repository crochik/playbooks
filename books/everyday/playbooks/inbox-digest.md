# Weekly inbox digest

Sorts the week's mail and drafts a digest of what needs you. It needs a mail
connection (an MCP server or an app tool) that can search messages.

Needs: Mail.

Asks for:
- since when: a date (default: a week ago)

## Collect
Search my mail for messages newer than **since when**, not from me.
Call them **emails**.

## Sort
For each of the **emails**, decide:
- category: billing, customer, internal or noise
- urgent: yes or no
- summary: one line, under 15 words

## Skip noise
Leave out the **sort** where category is noise.

## Draft
Write a short digest of the **skip noise** items, grouped by category,
urgent ones first.

## Check
Does the **draft** mention every urgent item in **skip noise**?
If not, go to Draft, at most twice.

## Show
Show me the **draft**.
