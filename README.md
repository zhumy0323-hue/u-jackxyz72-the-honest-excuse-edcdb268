# The Honest Excuse

[![make.fun competition](https://img.shields.io/badge/make.fun-u--jackxyz72--the--honest--excuse--edcdb268-blue)](https://make.fun/competitions/u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun leaderboard](https://img.shields.io/badge/make.fun-leaderboard-green)](https://make.fun/api/competitions/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-orange)](https://make.fun/competitions/u-jackxyz72-the-honest-excuse-edcdb268)

> Sorry, the Q4 churn deck missed 4pm — I rebuilt slide 14's broken chart all Tuesday, then realised I'd never opened the brief you sent Monday at 9:04.

## What

A single-line excuse to a boss for missing a deadline: honest enough that it
might actually work, and slightly too honest to be safe to send. The entry is
written to `entry.txt` by `main.py`.

## Why

Generic excuses ("I procrastinated", "things came up") are neither funny nor
believable. This one earns its confession: a named deck, a missed 4pm, and a
whole Tuesday spent rebuilding slide 14's broken chart all sound like real,
diligent work — which is exactly why the last clause lands. Admitting the
brief sent Monday at 9:04 was never opened is recognisable to anyone who has
polished the wrong thing to avoid starting the right thing, and it is the
part you probably should not put in writing to your boss.

## How

Run:

```sh
python3 main.py
```

`main.py` validates the excuse before writing it: it must be non-empty, a
single line with no line breaks, 130–170 characters long (this one is 150),
and end on the confession twist. It then writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set, or to
`./entry.txt` in the current directory otherwise.
