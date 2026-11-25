# {Company} ({TICKER}): {BUY | WATCH (engine) | PASS (analyst call)}, buy below {buy_below}
*Price {price} on {price_date} (Massive). Data through {latest filing, linked}. Type: {growth | financial | biotech}. Engine run: `python3 -m engine coverage/{TICKER}/model.json`.*

**In one sentence:** {why, in plain words; every number from the engine run}

| Expected return / yr | Compounded / yr | Chance of loss | Worst case | Buy below | Trim above |
|---|---|---|---|---|---|

**Engine decision: {BUY | WATCH}.** Gates that failed: {each failed gate and its reason, as printed}. Warnings: {as printed, or none}. {If PASS: the reason this is not worth following.}

## 1. Next event
| Date (basis) | Event | Market expects (implied move, data grade) | Our view | If good | If bad |
|---|---|---|---|---|---|

Is our view already in the price? {yes / no, with the arithmetic}

Price change over the last 20 trading days: {x%}. {If over 15%: the cause, with a source.}

## 2. Scenarios (bad case first)
| Scenario | Chance | What has to happen | Price in 3 years | Return / yr |
|---|---|---|---|---|

- **With year-3 multiples 20% lower:** expected {x%}/yr, buy below {y}, rating {z}.
- **Bad case check:** bad case {x%} against the real worst 2-year fall {y%} ({dates}).
- **Guidance check:** the Expected case against the company's own guidance or target.
- Chances and year-3 multiples are judgment. Reason for each: {…}

## 3. The numbers
- **Growth:** revenue, organic growth (goodwill check), FCF from the company's reconciliation, stock pay, FCF after stock pay, net cash or debt, shares (3 years + last 4 quarters).
- **Financial:** tangible book per share, ROE on tangible equity (6 years and its average), one-offs removed, credit losses, capital ratio, deposits or premiums growth, payout.
- **Biotech:** cash, yearly burn, runway in quarters; each drug's stage, trial, peak sales estimate, chance of approval (and source if overridden), development cost after year 3, and value.

## 4. What would prove us wrong
Three measurable things, each with a number: {metric, level, when we will know}.

## 5. Position
Size limit from the engine ({5% or 2% single-event}), buy levels, and what the portfolio loses in the worst case.

## 6. Ethics check
Where we looked (SEC, FTC, CFPB, state regulators, FDA, the 10-K legal note) and what we found, with dates. A finding of deceptive practice in the last 3 years excludes the name.

## 7. Estimates and gaps
Every input that is an estimate (with how it was made), and every `MISSING` item.

*Research, not personal financial advice.*
