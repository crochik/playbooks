# Learn AI by trying it

## How a lesson works

Each lesson follows the same short loop:

1. **Predict.** A question with no wrong answer yet: *Ask the same thing
   twice, do you get the same answer?*
2. **Try it.** You run it in a practice chat, often with a prompt ready to
   send, sometimes with a studio to move a setting and watch.
3. **What happened.** The guide explains the result, and a judge can check
   whether you saw what the lesson meant to show.
4. **Check.** One or two questions to lock it in.

Predicting first matters. People remember what surprised them, and a
guess you made yourself is the quickest way to find out what you assumed.

Practice chats are separate from your own. Nothing you type in a lesson
reaches your chats, settings or memory.

## The ideas behind it

A few ideas come back in almost every lesson. Knowing them up front makes
the rest click faster:

- **A model predicts the next word.** It scores every word that could come
  next and picks one, again and again. Temperature decides how adventurous
  the pick is. See [Dice in the machine](lessons/explorer-1.3.md).
- **It doesn't remember.** Every reply is computed from the text the app
  sends right then: the hidden first message, the chat so far, any files.
  "Memory" is the app putting things back in. See
  [It doesn't remember](lessons/explorer-3.1.md).
- **Where it runs decides cost and privacy.** On your device it is free and
  private but smaller; in the cloud it is bigger, paid, and your words
  travel. See [Who sees your words](lessons/explorer-2.4.md).
- **Tools give it hands, you keep the keys.** The model only *asks* for a
  tool; the app runs it, and you approve what matters. Text it reads can
  try to give it orders. See [Text that gives orders](lessons/explorer-6.5.md).

## Where to start

- **Curious how it works?** Start the Explorer path with
  [First contact](lessons/explorer-1.1.md).
- **Building an app?** The Developer path starts with
  [One call and its stream of events](lessons/developer-1.1.md).
- **New to Switchboard?** Start with [Your first chat](lessons/switchboard-1.1.md).

Each path goes from beginner to advanced, a unit at a time. Units mostly
stand on their own, so skip what you know.

## What you need

Most lessons run on a free model on your device, such as Gemma 4 E2B; the
app offers one when a lesson needs it. Lessons with tools need a model that
can call them and a little more room. When a cloud model would help, the
lesson says what it would cost before you choose it.

Some lessons work on sample files, such as
[a vendor's notes](files/vendor-acme.md). Open them to see what the model
will read.

The full list of paths, units and lessons is in [the outline](README.md).
