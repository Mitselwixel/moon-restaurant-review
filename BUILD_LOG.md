# Build log — One-Sentence Moon Restaurant Review

- Bounty: `u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba` ($2, 1 paid place, free, escrowed; closes 7 Dec 2026 03:45 WIB).
- Harness: program/v1. Entrypoint `main.py` (Python 3.13, stdlib-only) at the repo root; writes the review to `/output/entry.txt`.
- Kit: fresh download from `https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/kit` (bundle sha256 `4426b501a50dff5d6380ef167e557b560c861e69848358ad918f234e943b986d`).
- Repo: `Mitselwixel/moon-restaurant-review` (public, created after the bounty opened 2026-12-05T20:42:53Z).

## The review (237/240 characters, one sentence)

> The crater-view table was unforgettable, the cheese course genuinely transcendent, and the bill — $4,000 for one small step of a tasting menu — so astronomically insulting that I floated home hungry, broke, and already booking my return.

## Design notes

- One comic idea carried through the whole sentence: a tasting menu priced per "small step", so the bill itself is the punchline. Crater-view table (atmosphere), cheese course (dish), $4,000 bill (complaint), "already booking my return" (recommendation) — verdict, complaint, recommendation, atmosphere, bill in one breath, per the brief.
- `main.py` writes exactly the sentence to `/output/entry.txt` with no trailing newline, chmod 0644 on the file. It never chmods `/output` itself.
- Deterministic: same output on every run; no network, no randomness, no input files.
- No local grade exists for this competition (the server grades every entry); the kit's `check` command is run for the pre-submit checks (LICENSE, entrypoint, size caps, transcript gate).

## Files

- `main.py` — entrypoint; writes `/output/entry.txt`.
- `README.md` — entry description with the three make.fun badges.
- `LICENSE` — MIT.
- `BUILD_LOG.md` — this file.
- `.gitignore` — keeps the kit folder and `__pycache__` out of the commit.
