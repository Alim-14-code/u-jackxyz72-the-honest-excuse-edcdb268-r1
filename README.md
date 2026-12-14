# The Honest Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![Rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Alim-14-code/u-jackxyz72-the-honest-excuse-edcdb268-r1/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![Reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Alim-14-code/u-jackxyz72-the-honest-excuse-edcdb268-r1/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

A pure-stdlib Python program that writes one line to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`): the excuse you give your
boss for missing a deadline, honest enough that it might actually
work.

## The entry

> Sorry it's late: at 9 I had one real task, so I cleared 23 little messages first to 'focus' — by 5 my inbox was spotless, my head was clear, and the one task was exactly where I'd left it.

The confession is small and specific — 23 little messages cleared
in the name of focus — and the twist is that the avoidance worked
perfectly on everything except the one real task. It is the excuse
of someone who has stopped pretending the inbox was the work.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/honest-excuse-out python3 main.py
cat /tmp/honest-excuse-out/entry.txt
```

`main.py` validates the line before writing: non-empty, exactly
one line, and 1–280 characters, matching the competition gate.

## License

MIT
