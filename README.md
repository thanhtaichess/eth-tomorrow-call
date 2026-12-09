# ETH Tomorrow Call — Sharpest Price Call

![make.fun competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)
![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/thanhtaichess/eth-tomorrow-call/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/thanhtaichess/eth-tomorrow-call/reward.svg)

Entry for the make.fun bounty [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

## The call

> ETH falls to the $1,368 lower Bollinger band tomorrow: the Fed's Dec 9 decision delivers the 25bp hike futures price at 95%, landing on a relief bounce that wicked to $1,518 and failed. The call is dead if ETH trades at $1,519.

Direction, catalyst and invalidation, in one place:

- **Direction:** down — ETH falls to the lower Bollinger band at $1,368 tomorrow (spot ~$1,430 when the call was written, 24h range $1,406–$1,467, down ~13% on the week and ~32% on the month, off a relief bounce from the $1,243.20 low of Dec 5).
- **Catalyst:** the Federal Reserve's rate decision on Dec 9 at 2:00 p.m. ET, with futures pricing a 25bp hike to 4.00%–4.25% at about 95% odds — a hawkish print landing on a bounce with no bid above it.
- **Invalidation:** $1,519 — one tick above the Dec 7 rejection high of $1,518.35 (that wick is why the line names $1,518, not the round $1,500). If ETH trades at $1,519, the failed-bounce premise is gone and the call is wrong.

## What the program does

`main.py` (Python 3, standard library only, deterministic, no network) writes the call above to `/output/entry.txt`. Run it with:

```sh
python3 main.py
```

It honours `MAKEFUN_OUTPUT_DIR` if set, and defaults to `/output`.

## License

MIT — see [LICENSE](LICENSE).
