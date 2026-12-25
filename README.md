# Empty Mug, 3 PM: The Refill Text

[![make.fun · u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/Mahgal/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/Mahgal/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

Entry for the make.fun bounty of the same name. Free entry,
verified from the official kit: `competition.yaml` carries no
`entry_fee` field and `RULES.txt` has no entry-fee section.
The gate is one UTF-8 text of 1–159 characters at
`/output/entry.txt`.

## The text

> 3:04 PM. It's me, your mug. Empty since the 10 AM standup,
> I'm a ceramic paperweight with dreams, zero agenda.
> Refill me before I start attending meetings.

Four beats: the mug watching the clock past 3, five hours of
neglect since standup, the paperweight-with-dreams image
("zero agenda" sets up the punchline), and the closing
threat — refill me, or I escalate to meetings.

## Run

`python3 main.py` writes `entry.txt` (to `$MAKEFUN_OUTPUT_DIR`
or `/output`). `python3 main.py --selftest` audits the gate
length and every beat. Python 3 standard library only,
deterministic output.

MIT licensed; see `LICENSE`.
