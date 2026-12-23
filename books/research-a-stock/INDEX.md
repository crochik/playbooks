# Research a stock

[Research a stock](playbooks/research-a-stock.md) takes a ticker and gives a
one-page reading of it. This page explains what happens on the way, so you
can judge the answer for yourself.

## Three jobs, three tools

Ask a chat model "will this stock go up?" and one model does everything from
memory: it recalls old prices, does sums in its head and writes something
that sounds sure. This playbook splits the job, and gives each part to
something good at it:

1. **Looking things up** is a search. Five of them: prices, company news,
   industry news, analysts and the economy. News is from the last 30 days.
2. **The sums** are the app's. *Numbers* measures the change over 5 and 20
   trading days, the high and low, and whether recent volume is above
   average. No model touches the arithmetic.
3. **The judgement** is a decision model's. It gets the evidence and eight
   fixed questions, and can only pick from the answers each one allows.

## What a decision model is

A chat model writes. A decision model only chooses: yes or no, one of a few
labels, or a level on a scale. It gives each possible answer a probability,
and the page shows the one it picked. "Higher in 30 days: yes, 58%" means it
leans to yes, and only just.

Read the percentages with two things in mind:

- **They are about the evidence, not the future.** The model says how
  strongly the text it read points to an answer. News that is wrong or
  missing makes it sure of the wrong thing.
- **Near 50% on a yes or no means it doesn't know.** That is an answer too,
  and for next month's price it is often the honest one.

If you let your chat model answer instead, the page still works, but its
percentages are guesses.

## Reading the page

- **Evidence quality** first. If it says *thin*, stop there: the other
  answers rest on very little.
- **The five signals** next. When they disagree, the overall view hides an
  argument worth reading yourself.
- **What it read** is above the page, with links. Open one or two and check
  that they are about the right company: short tickers get mixed up.

## What it applies to

*Use it for* a first look at a company you are curious about, or to see what
the month's news adds up to. It works best for large companies that are in
the news.

*It won't* tell you what to do with your money, know your situation, or see
anything published after it ran. It doesn't look at a company's accounts.

## Make your own

The shape works for any question with evidence behind it: look up, measure,
then ask fixed questions. In Switchboard on a computer, make a copy and
change the searches and the questions, for a product to buy or a town to
move to. A field of the kind
`yes or no: …`, `one of a, b or c: …` or `a scale of low, medium, high: …`
goes to the decision model.
