# Cat's Out-of-Office — the fern negotiation

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/berkahmuse/cat-out-of-office-berkahmuse-0311/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/berkahmuse/cat-out-of-office-berkahmuse-0311/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)


Entry for the make.fun bounty
[Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5):
one funny line, the out-of-office auto-reply a cat sets up while its owner
is on vacation.

The angle: a vengeful cat turned hostage negotiator. The feeder clicked
empty, so the fern is a hostage, its deadline falls before the owner
returns, and the ransom is tuna.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` validates the line (single line, 1–200 characters, not only
whitespace) and writes it as UTF-8 to `entry.txt` in `OUTPUT_DIR`
(default `/output`). Output is deterministic: every run is byte-identical.

See `DUEL.md` for the candidate brainstorm and internal two-order duel
that picked the final line.
