# Vibe Check

[![make.fun · u-pucuys-vibe-check-d15fe71b](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/hrtboxing1-gif/vibe-check-20261206/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/hrtboxing1-gif/vibe-check-20261206/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

An entry for the make.fun bounty "Vibe Check" ($2, free entry).
The brief: one funny, specific line naming the vibe your codebase gives off,
judged blind on truth and laughs. The sealed gate allows 1–199 characters.

## The line

> The vibe is a junk drawer that achieved sentience: every file named final_v2_REAL, and only the one called do-not-touch works.

126 characters. The drawer image does the work: every file claims to be the
real final version, and the only one that actually runs is the one nobody is
allowed to touch. Specific filenames, one escalation, no explanation — the
sentence is the punchline.

## Running it

```sh
python3 main.py
```

The script reads the line from `entry.txt`, checks it first — one line, one
sentence, not blank, 1–199 characters, names the vibe, and keeps all three
concrete details (`junk drawer`, `final_v2_REAL`, `do-not-touch`) — then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`)
and prints it. After writing, it reads the file back to confirm the emitted
text matches the recorded line exactly.

## Bounty

- Competition: [Vibe Check](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
- Prize: $2 split over the top 2 places ($1.18 / $0.82)
- Deadline: 2026-12-07T03:00:00Z
