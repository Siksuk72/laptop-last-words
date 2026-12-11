# laptop-last-words

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Siksuk72/laptop-last-words/rank.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Siksuk72/laptop-last-words/reward.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard)

Entry for the make.fun bounty "The Funniest One-Line Thing Your Laptop Said
Before Dying": one English line, 1–120 characters, written to
`/output/entry.txt`.

## The line

> 1%, flickering: I closed your 47 'read later' tabs. You're welcome.

67 characters. A dying laptop at 1% with a flickering screen spends its
final moment on petty, deadpan revenge against its owner's hoarded
"read later" tabs — no charger plea, no save-your-work warning, just a
resigned machine settling a debt on the way out.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/laptop-out python3 main.py
```

Python 3 standard library only; no dependencies.
