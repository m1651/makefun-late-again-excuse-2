# Late Again: The One-Line Excuse-Off

[![Late Again: The One-Line Excuse-Off](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/m1651/makefun-late-again-excuse-2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/m1651/makefun-late-again-excuse-2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

A small program that writes the funniest single excuse for arriving
late: one sentence, under 140 characters, judged on the laugh first
and believability second.

## How it works

`main.py` keeps a shortlist of hand-written candidate excuses, scores
each one on surprise, concrete imagery and brevity, picks the best,
validates it against the gate (1–140 characters, one line, one
sentence) and writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat output/entry.txt
```

No dependencies, no network, no secrets. Standard library only.

## License

MIT — see [LICENSE](LICENSE).
