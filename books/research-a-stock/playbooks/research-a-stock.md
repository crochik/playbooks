# Research a stock

Looks up a stock's prices and the last month of news, and has a decision
model say what they point to. Not financial advice.

Needs: Valyu, Numbers, a decision model.

Asks for:
- ticker: the stock's ticker symbol, like AAPL

## Month ago
Use Numbers › date_add with days: -30

## Price history
Use Valyu › valyu_search
- query: **ticker** stock price and volume per day over the last 3 months
- included_sources: valyu/valyu-stocks
- max_num_results: 3

## Price summary
Use Numbers › series_stats
- data: **price history**
- value: close
- volume: volume
- over: 5, 20

## Company news
Use Valyu › valyu_search
- query: **ticker** company news: earnings, guidance, products
- start_date: **month ago date**
- max_num_results: 3
- response_length: 1200

## Industry news
Use Valyu › valyu_search
- query: trends and competitors in the industry of the company with ticker **ticker**
- start_date: **month ago date**
- max_num_results: 3
- response_length: 1200

## Analyst views
Use Valyu › valyu_search
- query: **ticker** stock analyst ratings and price targets
- start_date: **month ago date**
- max_num_results: 3
- response_length: 1200

## Economy
Use Valyu › valyu_search
- query: interest rates, inflation and other economic risks for **ticker** stock
- start_date: **month ago date**
- max_num_results: 3
- response_length: 1200

## Reading
Judge the stock **ticker** over the next 30 days, using only the **price summary**, the **company news**, the **industry news**, the **analyst views** and the **economy**. Decide:
- evidence quality: a scale of thin, partial, strong: how much recent evidence about this company is there?
- price signal: one of bullish, neutral or bearish: what do the price summary's changes and volume suggest?
- company signal: one of bullish, neutral or bearish: what does the news about the company suggest?
- industry signal: one of bullish, neutral or bearish: what does the news about its industry suggest?
- analyst signal: one of bullish, neutral or bearish: what do the analysts suggest?
- economy signal: one of bullish, neutral or bearish: what do interest rates, inflation and other economic risks suggest?
- higher: yes or no: will the stock's price be higher 30 days from now than its last price?
- overall view: a scale of strongly bearish, bearish, neutral, bullish, strongly bullish: what does all of the evidence together suggest?

## What it read
Show me:
### Company news
**company news**

### Industry news
**industry news**

### Analysts
**analyst views**

### Economy
**economy**

## Result
Show me:
### **ticker**: the next 30 days

| Question | Answer | How sure |
|---|---|---|
| How good is the evidence? | **evidence quality** | **evidence quality confidence** |
| Prices | **price signal** | **price signal confidence** |
| Company news | **company signal** | **company signal confidence** |
| Industry news | **industry signal** | **industry signal confidence** |
| Analysts | **analyst signal** | **analyst signal confidence** |
| Economy | **economy signal** | **economy signal confidence** |
| Higher in 30 days? | **higher** | **higher confidence** |
| Overall | **overall view** | **overall view confidence** |

### Prices

| Measure | Value |
|---|---|
| Period | **price summary period** |
| Last price | **price summary last** |
| Change over 5 trading days | **price summary change percent 5**% |
| Change over 20 trading days | **price summary change percent 20**% |
| Change over the period | **price summary change percent all**% |
| High | **price summary high** |
| Low | **price summary low** |
| Recent volume against average | **price summary volume recent vs average** times |

A model's reading of public information, not financial advice.
