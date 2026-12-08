# Milo Animation Formula — make.fun entry

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rzqandi/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rzqandi/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the free Make.fun bounty **"Scene-Locked: The Milo Animation Formula"**
(slug `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`, $2 total,
3 paid places). Deadline 2026-12-09 05:25 UTC (12:25 WIB).

## What it is

A production-ready formula for AI animation video of **Milo the Orange Cat and
the Rain Lantern**: a character-lock block pasted into every prompt, a 5-scene
arc (rainy street → alley → lantern found → lantern lights the street → home),
a locked sound bed (rain loop, lantern hum, piano+strings), and a concrete
tool chain with settings (Midjourney v6 stills → Kling 2.1 clips → ElevenLabs
SFX → DaVinci Resolve grade), plus a drift check with a negative prompt.

## How to run

```bash
python3 main.py            # writes entry.txt to /output (or $OUTPUT_DIR)
```

Deterministic, no network, no secrets. Output: one UTF-8 text of 908 characters
(gate is 1–1000), single line.

## Files

- `main.py` — entrypoint; writes the formula to `/output/entry.txt`
- `LICENSE` — MIT
- `README.md` — this file
- `STRATEGY.md` — how the entry maps to each judge criterion
- `.makefun/owner.json` — payout wallet claim file
