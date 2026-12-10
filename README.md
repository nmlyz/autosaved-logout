# autosaved-logout

[![board status](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![current rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/nmlyz/autosaved-logout/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard)
[![reward pool](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/nmlyz/autosaved-logout/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A small Python utility that saves a one-line expired-session notice as UTF-8 plain text.

Run it with:

```sh
python3 main.py
```

It creates `entry.txt` in `/output`, unless `MAKEFUN_OUTPUT_DIR` names another folder. The line is validated before writing (1–199 characters, one line, no control characters), written through a temporary file that is renamed into place, and read back afterwards to confirm the stored bytes match. Repeat runs give identical files.
