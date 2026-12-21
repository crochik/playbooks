---
title: Research a stock
author: Switchboard
tags: [money, research, decisions]
color: green
icon: money
description: Type a ticker and get its price summary, the month's news, and a decision model's reading of both, with how sure it is.
---
# Research a stock

**The goal:** a quick, honest first look at a stock. You type a ticker. The
playbook looks up its prices and the last month of news, works out the price
numbers exactly, and asks a decision model eight fixed questions about what
it found. You get a page with each answer, how sure the model is, and the
text it read.

**This is not financial advice.** It reads public information and gives an
opinion about it. A model can't know the future, and we haven't measured how
often its answers about stocks come true. Don't buy or sell because of it.

**What it needs**

- **Valyu**, a search service with stock prices and news. You need a free
  account and its key. In December 2026 a new account's free credits covered
  every source for the first month; after that, stock prices needed a paid
  plan ([Valyu's prices](https://docs.valyu.ai/pricing)). A run is five
  searches with up to three results each.
- **A decision model**, such as Jev, with its own key. Your chat model can
  answer instead, but then the percentages are guesses.
- **Numbers**, which is part of the app.

The ticker and the searches go to Valyu. The price summary and the news it
found go to the decision model you chose.

## Credit

The idea comes from [Jevinik](https://github.com/unicodeveloper/jevocks) by
Prosper Otemuyiwa, a web app that researches a ticker with Valyu and Jev:
the five kinds of evidence, the price summary and the typed questions follow
it. This book is written from scratch for playbooks and isn't affiliated
with Jevinik, Valyu or Jev.
