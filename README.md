# The Funniest Sick-Day Excuse

[![Bounty](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36.svg)](https://make.fun/c/u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![Rank](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/Fauziwildan0856/makefun-sick-day-excuse-20261127/rank.svg)](https://make.fun/c/u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![Reward](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/Fauziwildan0856/makefun-sick-day-excuse-20261127/reward.svg)](https://make.fun/c/u-zeroxfive-the-funniest-sick-day-excuse-37423a36)

My entry for the make.fun bounty **The Funniest Sick-Day Excuse** — a single line, in one breath, that someone could send to call in sick:

> "I can't come in today — my back went out carrying the team's deadline, and my doctor prescribed a full day of not thinking about it."

The entry is one line of 132 characters, under the 200 character limit.

## How it works

`main.py` (Python standard library only) holds the entry in the `ENTRY` constant and checks it before writing anything: it must be non-empty, not only white space, and at most 199 characters (`MAX_CHARS = 199`). It then writes the entry to `entry.txt` inside the output directory from the `MAKEFUN_OUTPUT_DIR` environment variable (falling back to `/output`), reads the file back, and verifies it is valid UTF-8, within the 1–199 character range, not only white space, and byte-identical to the `ENTRY` constant. On success it prints the path, the character count and the SHA-256 of the file and exits 0; on any failure it prints an error message and exits non-zero.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Bounty

- Competition: `u-zeroxfive-the-funniest-sick-day-excuse-37423a36`
- Competition page: https://make.fun/c/u-zeroxfive-the-funniest-sick-day-excuse-37423a36
- Deadline: 27 November 2026, 17:10 UTC
- Prize pool: $2 (1st $1, 2nd $0.50, 3rd $0.50)

## License

MIT — see [LICENSE](LICENSE).
