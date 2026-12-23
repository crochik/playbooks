# Everyday playbooks

## Why a playbook and not just a chat

Ask a model for "the action items in these notes" and you get a good
answer most of the time. Most of the time is the problem: one day it
skips an item, invents an owner, or answers a different question. A chat
also grows: by the tenth message the model is reading everything that came
before, and small models start to lose track.

A playbook splits the job into steps and gives each step only what it
needs. Three ideas carry it:

- **Small steps, fresh context.** Each step is its own short request, so
  a small model on your device does work that would otherwise need a big
  cloud one.
- **Answers a program can read.** A step that ends with `decide:` asks for
  named fields (owner, due, item) instead of prose, so the next step and
  the result table can use them.
- **Checks you can see.** A step such as *Does the recommendation name one
  of the options? If not, go to Recommend, at most twice* catches the
  common mistakes before they reach you. The "at most" keeps a loop from
  running forever.

What the model writes stays marked as the model's until a check or you
confirm it, and a playbook can only use the tools it names under
**Needs**.

## The playbooks

### Decide

[Compare options](playbooks/compare-options.md) weighs each option on its
own (who it suits, two pros, two cons), then recommends one and checks the
pick really is one of your options.

*Use it for* choosing between a handful of things you can name: tools,
vendors, offers, plans. *It won't* gather facts for you: it works from what
the model already knows and what you tell it in the decision.

### Meetings and messages

[Action items from meeting notes](playbooks/meeting-notes.md) finds every
promise in pasted notes and turns it into a row: who, what, by when. It
uses the meeting date to turn "Friday" into a real date.

*Use it for* notes, transcripts, long chat threads. If nobody agreed to do
anything, it says so and stops.

[Read a message](playbooks/read-a-message.md) gives a short, neutral
reading of one message: what it says, what it gives back of what the
other person said, what it leaves unanswered, and where each of you
stands. It reads what a message *does*, not what anyone *feels*: it never
guesses intentions. It keeps a few lines about each person in Notes, so the
next reading builds on the last.

*Use it for* a message that annoyed you, or a draft of your own before you
send it.

[Weekly inbox digest](playbooks/inbox-digest.md) sorts the week's mail
into billing, customer, internal and noise, drops the noise, and drafts a
digest with the urgent items first, then checks none were left out.

*Use it for* a Monday catch-up. It needs a mail connection: an MCP server
or an app tool that can search your messages.

[Email triage](playbooks/email-triage.md) works through a folder of
emails saved as .eml files, one per file. For each one it finds who wrote
it, their address and how they sound (positive, neutral or negative),
drafts a reply and saves it as an .eml file in the chat's own files, then
shows everyone in a table.

*Use it for* a pile of exported messages: a support inbox, replies to a
form, a backlog. In AI Player, add the emails when it asks for files. In
Switchboard, pick the folder as a drive, or mount it in a chat and ask the
chat to run it. It does up to 100 emails a run.

## Make your own

AI Player runs playbooks; Switchboard on a computer writes them. There, open
any of these and use **Make a copy** to change a step, or start one
with **New playbook** and **Ask AI** to draft it. A good first change: add
a step to Compare options that asks for your budget and rules out what
goes over it.

To share one with everyone, see
[how to contribute](https://github.com/crochik/playbooks/blob/main/CONTRIBUTING.md).
