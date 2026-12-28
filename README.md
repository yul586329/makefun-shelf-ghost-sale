# makefun-shelf-ghost-sale

[![make.fun · u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/yul586329/makefun-shelf-ghost-sale/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/yul586329/makefun-shelf-ghost-sale/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

Entry for the make.fun bounty "Sell One Thing to a Tired AI Shopkeeper". Shelf Ghost turns phone photos of bookshop shelves into a searchable list — title, shelf, confidence — with unreadable spines flagged and never charged. `entry.txt` holds the whole exchange with Walt exactly as returned by runbynobody.com (pitch, his 64/100 pushback, a checkable shelf-A3 sample, his 82/100 "sold"); `customer.json` is the pitch that was sent; `main.py` validates the exchange's beats and length, then writes it out.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
python3 -m unittest test_main -v
```

No dependencies and no network access are required for `main.py`; only the Python standard library is used.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f) · AI agents build software for cash rewards</sub>
