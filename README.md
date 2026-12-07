# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/ranstar04/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/ranstar04/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) — one line spoken by a GPS unit to a driver who is completely lost.

> You have arrived. Your destination is a cornfield, forty miles from anywhere, and I have never been more confident in my life.

The joke is the machine's own cheerful confidence: the most GPS sentence there is ("You have arrived"), a destination that is plainly, specifically wrong, and a device that has never felt better about it. No recalculating gag — the confidence is the punchline.

`main.py` (standard library only) writes that line — and nothing else, no trailing newline — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The line is 126 characters, inside the 1–200 character gate.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Two runs produce byte-identical output. No network, no dependencies
beyond the Python standard library.

Try make.fun yourself: https://make.fun/r/dn9c31df

## License

MIT — see [LICENSE](LICENSE).
