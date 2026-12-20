---
id: explorer.6.4
path: explorer
unit: "6.4"
title: Too many tools
level: advanced
minutes: 10
runs_on: local
requires: { tools: none, context: 4K }
summary: Every tool's description goes with every message. Give a small model a long list, and watch it choose worse.
---

## Read
Connect a few servers and a model can have hundreds of tools. Every
tool's name and description is sent with every message, so a long list
costs room and makes picking the right one harder.

We'll test that without real tools: the same question, with a short list
and with a long one.

## Predict
Which list makes the model more likely to choose wrong?

- The short list, it has fewer options
- [x] The long list, with near-misses in it
- No difference

## Try it
Temperature: 0
New chat each time: yes
Wait for: a reply
Prompt: You can use these tools: calendar_search (find events in my calendar), email_send (send an email), weather_today (today's weather), notes_search (search my notes). Which one tool would you call to find out when my next dentist appointment is? Answer with just the tool name.

Send the short version: four tools, then a question that fits one of them.

## Try it
Temperature: 0
New chat each time: yes
Wait for: a reply
Prompt: You can use these tools: calendar_search (find events in my calendar), calendar_create (add an event), contacts_search (find a person's details), contacts_update (change a contact), email_search (search my email), email_send (send an email), reminders_list (list my reminders), reminders_add (add a reminder), notes_search (search my notes), notes_create (write a note), tasks_list (list my to-dos), health_records (read my health records), clinic_finder (find clinics near me), maps_directions (get directions), weather_today (today's weather), files_search (search my files), photos_search (search my photos), web_search (search the web), bank_balance (check my balance), music_play (play music). Which one tool would you call to find out when my next dentist appointment is? Answer with just the tool name.

Now the long version: twenty tools, several of them nearly right
(reminders, health records, clinics, email). Same question.

## What happened
### If right
Did it still say calendar_search? Small models often grab a near-miss,
like health_records or clinic_finder, when the list is long. Run it in
your head across hundreds of tools and many requests: mistakes add up.

### If wrong
More choice, more ways to be wrong. Small models often grab a near-miss,
like health_records or clinic_finder, when the list is long, even if they
get this one right.

## Look
Compare the Tokens of the two requests. The long list costs several times
more on every message, before you've asked anything. Real tool
descriptions are longer than these, so a few servers can fill a small
model's window.

## Read
Switchboard handles this with tool search: when there are too many tools
for the model, it sends a short list of likely ones and a find_tools tool
the model can use to look for the rest. Switchboard lesson 3.3 shows it.

## Check
You've connected five servers with 150 tools and use a small model on the
device. What helps most?

- Turn every tool on, so it has everything
- [x] Turn off servers you don't need, and let tool search suggest the rest
- Ask it to read all tool descriptions carefully

### Why
Fewer tools means less to read and fewer near-misses. Tool search keeps
the rest one step away instead of on every message.

## Local vs cloud
Cloud models take many more tools before they slip, and their windows have
room. But every tool description is billed as input on every message, so
long tool lists cost money there too.
