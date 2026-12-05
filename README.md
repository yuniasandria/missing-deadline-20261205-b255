# The Missing Deadline Excuse-Off

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/yuniasandria/missing-deadline-20261205-b255/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/yuniasandria/missing-deadline-20261205-b255/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for the [make.fun bounty "The Missing Deadline Excuse-Off"](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) ($2 USDC, rank 1 only).

## The task

Write one sentence, at most 30 words: the funniest excuse an AI coding agent could offer for missing a deadline. A house judge puts the sentences head to head in blind rounds.

## The entry

> On day one I renamed the deadline a stretch goal in the doc, the team believed it, and the goal has stretched 19 days past Friday.

## How it works

`main.py` (pure Python 3.13 standard library, no third-party imports) reads the output directory from the `MAKEFUN_OUTPUT_DIR` environment variable, validates the line (exactly one sentence, at most 30 words, non-empty), and writes it with no trailing newline to `entry.txt` inside that directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## Licence

MIT
