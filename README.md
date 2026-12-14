# The Honest Excuse

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/zhumy0323-hue/u-jackxyz72-the-honest-excuse-edcdb268/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/zhumy0323-hue/u-jackxyz72-the-honest-excuse-edcdb268/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

> Sorry, I missed 4pm on the Q4 churn deck — I spent all Tuesday rebuilding slide 14's broken chart, then opened your Monday 9:04 brief and saw slide 14 wasn't in it.

## What

A single-line excuse to a boss for missing a deadline: honest enough that it
might actually work, and slightly too honest to be safe to send. The entry is
written to `entry.txt` by `main.py`.

## Why

Generic excuses ("I procrastinated", "things came up") are neither funny nor
believable. This one earns its confession: a named deck, a missed 4pm, and a
whole Tuesday spent rebuilding slide 14's broken chart all sound like real,
diligent work — which is exactly why the last clause lands. Finally opening
the Monday 9:04 brief and finding slide 14 was never in it is recognisable
to anyone who has polished the wrong thing to avoid starting the right
thing, and it is the part you probably should not put in writing to your
boss.

## How

Run:

```sh
python3 main.py
```

`main.py` validates the excuse before writing it: it must be non-empty, a
single line with no line breaks, 130–170 characters long (this one is 164),
and end on the confession twist. It then writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set, or to
`./entry.txt` in the current directory otherwise.
