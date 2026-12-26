# Saha — ساحة

**A security lab that opens in your browser in about a minute. Twelve challenges, Arabic first, nothing to install.**

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/engineerahmedmansouri-cell/saha)

![The lab after a fresh codespace](docs/codespace.png)

## The problem

Learning security hands-on usually needs three things most people do not have: a Linux machine, a
machine strong enough to run one, and material written in their own language. The beginner material
that does exist is in English, and half of it assumes a paid course around it.

Saha removes all three. A GitHub Codespace is free, runs in the browser on a phone, and this repository
turns it into a working lab in one command: the tools installed, twelve challenges built, and a script
that solves all twelve to prove they work.

## Open it

1. Press the button above (or open `https://codespaces.new/engineerahmedmansouri-cell/saha`).
2. Wait for the build. The first one takes two or three minutes.
3. The terminal ends with the twelve challenges built and solved by the verifier. Start at `challenges/01-base64`.

No card, no local install. The free personal account includes 120 core-hours a month, which is about
60 hours on a two-core machine, and the codespace stops itself when you close the tab.

## The challenges

| # | Challenge | Field | Level |
| --- | --- | --- | --- |
| 01 | A coded letter | Encoding | beginner |
| 02 | A shifted message | Encoding | beginner |
| 03 | Sixteen-base numbers | Encoding | beginner |
| 04 | Inside the program | Binaries | beginner |
| 05 | The token that was removed | Git history | intermediate |
| 06 | A visitor who was not a visitor | Log analysis | intermediate |
| 07 | The station photograph | Steganography | intermediate |
| 08 | A word from a list | Hash cracking | intermediate |
| 09 | One permission too many | Linux | advanced |
| 10 | A script every five minutes | Linux | advanced |
| 11 | The table that is not shown | Web | advanced |
| 12 | Four layers | Encoding | advanced |

Each challenge has its own folder with a short Arabic brief, a hint, and the files. The solution for
each one is in `solutions/`, written to teach the idea, not only the answer.

## Tools in the box

`python3` and pwntools, `nc`, `binwalk`, `exiftool`, `steghide`, `john`, `sqlmap`, `sqlite3`, `ffuf`,
`jq`, `curl`, `gcc`, `gdb`, `binutils`, `xxd`, `tree`.

## How it works

```
tools/build.py     builds the twelve challenges from one definition list
tools/verify.py    solves all twelve and fails if any answer is missing
setup.sh           installs the tools, builds, then verifies (runs on codespace create)
challenges/        generated, one folder per challenge
solutions/         one file per challenge
```

Building and verifying by hand:

```bash
python3 tools/build.py
python3 tools/verify.py
```

The verifier is the reason the lab can be trusted: it solves every challenge with the same tools a
learner has, so a broken challenge fails the build instead of wasting someone's evening.

## License

MIT. See `LICENSE`.
