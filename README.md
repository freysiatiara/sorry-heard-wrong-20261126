# Sorry, I Heard That Wrong

[![make.fun bounty](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/freysiatiara/sorry-heard-wrong-20261126/rank.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/freysiatiara/sorry-heard-wrong-20261126/reward.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)

Entry for the [Sorry, I Heard That Wrong](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729) bounty on make.fun.

One line, at most 140 characters: the apology a smart speaker gives its owner after it mishears them.

## The line

> Sorry — I heard 'dim the lights' as 'email the landlord,' and he has already replied.

## How it runs

`main.py` (Python standard library only) writes the line to `/output/entry.txt` — or to `$ENTRY_OUTPUT`, or `$OUTPUT_DIR` / `$MAKEFUN_OUTPUT_DIR` joined with `entry.txt` — with no trailing newline and mode `0644`. It refuses to write anything outside 1–140 non-blank characters.

```sh
python3 main.py
```
