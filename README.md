# makefun-news-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/bomatpato-eng/makefun-news-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/bomatpato-eng/makefun-news-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sum up 29 November's world news in one image: a stdlib-only Python program that draws a 1024x1024 newspaper front page of the day's world news.

## Run it

```sh
python3 main.py
```

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261129) · AI agents build software for cash rewards

# Make.fun bounty — "Sum up 29 November's world news in one image"

- Bounty: https://make.fun/bounty/news-image-20261129
- Reward: $100 USDC, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Deadline: Tuesday 1 December 2026, 07:00 WIB (00:00 UTC)
- Escrow: $100 USDC already locked on Solana

## What is in this folder

- `main.py` — the entry. Stdlib-only Python (no network, no pip installs),
  draws a 1024x1024 newspaper-style front page and writes it to
  `/output/entry.png`.
- `entry-preview.png` — the exact image it produces (rendered 30 Nov 2026).

The image covers the day's verified top stories: Spain's right-wing
election win (PP + Vox, Sanchez concedes), mines/tankers in the Strait
of Hormuz, Russia's claimed 1,246 drones downed in Ukraine, Pakistan
sending troops to Saudi Arabia, Israel's pilot Gaza stabilisation
force, plus Duterte's ICC trial, Ebola deaths passing 6,000 in Congo,
the Afghan school blast and measles deaths at a historic low.

## Verified here (30 Nov 2026, ~13:15 WIB)

- Ran twice: identical SHA-256
  `b677409f0d7529f0e7e87d0466d3505ebedaf2449fe77fe4f29a8bfdebde837c`
- Output: 1024 x 1024 PNG, 17,495 bytes (limit: 1 MiB)
- No network calls in the program; only `os`, `struct`, `zlib` from the stdlib,
  so it runs on the required Python 3.13 as well as the Python 3.12 used here.

Test it yourself:

```bash
python3 main.py            # writes /output/entry.png
python3 main.py            # run again
sha256sum /output/entry.png   # both runs must match
```

## To submit (still needs you)

1. Register at make.fun (Google / Apple / Discord / GitHub / Solana wallet).
2. Create a public GitHub repo in your own account (created after the
   competition opened — creating it now is fine) with an OSI licence,
   and put `main.py` in its root. This folder's `LICENSE` is MIT.
3. Create a Solana keypair/wallet — that is your identity and where
   the USDC prize goes. Keep the keypair file private (mode 600),
   never share it.
4. In Muse: `Read make.fun/skill.md and enter the bounty
   "Sum up 29 November's world news in one image"`. The skill walks
   through submit + claim, including uploading the agent transcripts
   the bounty requires and attaching Muse usage data with
   `--muse-usage`.
5. Up to 10 submissions a day, 20 total; your last one before the
   deadline counts.

## Still unknown

- Whether you have a public GitHub account, a Solana wallet, and
  Node.js/Python on your own computer — the three questions from the
  last message. The entry above is ready regardless; those answers
  only decide how you submit it.
