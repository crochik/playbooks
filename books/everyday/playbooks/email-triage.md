# Email triage

Reads a folder of emails saved as .eml files, one email per file. For each
one it finds who wrote it, their address and how they feel, drafts a reply
and saves it as an .eml file in the chat's own files. Then it shows a table.

Needs: Files.

Asks for:
- inbox: a drive or folder with the .eml files, like /Inbox; /chat is the files added here (default: /chat)
- tone: how replies should sound (default: warm and brief)

## Find the emails
Use Files › list
- path: **inbox**
- glob: *.eml
- exclude: chat/replies/**
- format: paths
Call them **emails**.

## Stop if empty
If there are no **emails**, stop.

## Read
For each of the **emails**, use Files › read with path: **email**
Call them **messages**.

## Understand
For each of the **messages**, read it and answer:
- file: the email's file name without its folder, like order.eml
- name: the sender's name, or their address when no name is given
- email: the sender's email address only
- subject: the email's subject
- message id: the Message-ID header, with its angle brackets, or empty
- sentiment: positive, neutral or negative
- summary: what they want, in one sentence
Call them **senders**.

## Draft
For each of the **senders**, write a reply to their email in a **tone** tone.
Write it as a complete .eml file: the headers To (their name and address),
Subject (Re: and their subject), In-Reply-To and References (the message id,
when there is one) and Content-Type: text/plain; charset=utf-8, then an empty
line, then the reply. Sign it "Me". Answer:
- eml: the whole .eml file
Call them **replies**.

## Save
For each of the **replies**, use Files › write
- path: /chat/replies/re-**file**
- content: **eml**
- mode: overwrite

## Show
Show me the **senders** as a table.
