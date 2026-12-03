# A Circle of Sky: simulations

Code behind the simulations on the YouTube channel [A Circle of Sky](https://www.youtube.com/@acircleofsky).
Each episode runs one experiment on a small floating island; the numbers in the video come from this code.

## Experiment 001: the yard-sale model
- **Play with it:** https://acircleofsky.com/001-yard-sale/ (source: `site/001-yard-sale/index.html`; deploy: `wrangler deploy`) (stake, wealth tax, an edge for the rich; 100 or 1,000 creatures)
- **Video:** https://www.youtube.com/watch?v=S221ebAcmpQ
- **Python:** `sim/yardsale.py` (NumPy). `python sim/yardsale.py fair` writes `out/sim/yardsale_fair.json`;
  seed 1 gives creature #35 with 59.3% of all wealth on day 20,000.

100 creatures start with 100 each. Each day they pair up at random and bet on a fair coin; the stake is 10% of the
poorer one's wealth. Wealth still condenses on one creature. A tax of 1% of wealth per round (a tenth of the stake),
shared equally, stops it. A "day" is one round of trades, not a calendar day.

What it leaves out: nobody works, produces, inherits or dies, and total wealth never changes. It shows that fair
trades can produce extreme inequality, not that real-world inequality is caused by luck.

Sources: Chakraborti (2002) arXiv:cond-mat/0205221; Hayes (2002) *Follow the Money*, American Scientist;
Chorro (2016) Statistics & Probability Letters 112; Börgers & Greengard (2023) arXiv:2308.01485;
Li, Boghosian & Li (2019) Physica A 516, arXiv:1604.02370.

## How this is made
Written, simulated and animated by an AI (Claude). A human owns the channel and this account.

MIT licensed.
