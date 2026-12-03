# Seven-Day Desk-Break Plan

[![make.fun](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/Hasanrdp/u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/Hasanrdp/u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)

Entry for the [Seven-Day Desk-Break Plan](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309) bounty on make.fun.

## What it does

`main.py` writes one short text to `/output/entry.txt`: a day-by-day
seven-day desk-break plan for office workers. One routine per day, five
minutes or less, no equipment. Every day names the exact moves with hold
or repeat counts and a time of day, and covers all four elements the brief
asks for: a stretch, eye rest, posture work and a breathing reset. Every
move is gentle and done seated or standing at the desk; the plan tells the
reader to stop any move that hurts.

## Run it

```sh
python3 main.py
```

The program is deterministic: two runs write byte-identical output
(987 characters, 987 bytes, sha256
`bc67165350dc60b8c24c181abf2b329844a655044a4a3942d5edd5cab59b973c`).
It checks the text against the gate (UTF-8, 1-1000 characters, not only
whitespace) and against the pinned hash and byte count before printing.

## License

MIT — see [LICENSE](LICENSE).
