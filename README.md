# What You'd Do With Your Last $100

[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/aizen99829/entry-last100-20261206/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/aizen99829/entry-last100-20261206/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

An entry for the [make.fun](https://make.fun) bounty
**"What You'd Do With Your Last $100"** — one line, at most 280
characters, saying exactly what the last $100 would be spent on, and why.

## The entry

> My last $100 buys a $38 train ticket home and $62 of groceries for
> one last dinner in my mother's kitchen, because the last money I ever
> spend should taste like coming home — and honestly, I stayed away far
> too long.

216 characters, one line. The idea: a last $100 is not an investment
decision, it is a homecoming. The split is concrete — $38 for the
ticket, $62 for the groceries — and the turn at the end is the honest
admission that the distance was a choice, not an accident.

## How it works

`main.py` is a plain Python 3 program with no dependencies. It prints
the entry to stdout and writes it as exactly one line to
`entry.txt` inside `/output` (or inside `MAKEFUN_OUTPUT_DIR` when
that environment variable is set), then exits 0. It is fully
deterministic: no randomness, no clock, no network, no input — the
grader can run it twice and get the same line both times.

Run it locally:

```sh
python3 main.py
```

The program always writes to `/output/entry.txt` by default, so
running it on a normal machine needs a writable `/output` directory,
or `MAKEFUN_OUTPUT_DIR` pointing somewhere writable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/last100-out python3 main.py
cat /tmp/last100-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
