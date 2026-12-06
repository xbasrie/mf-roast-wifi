# One Line, No Mercy: Roast Your Wi-Fi

[![make.fun](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/xbasrie/mf-roast-wifi/rank.svg)](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/xbasrie/mf-roast-wifi/reward.svg)](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

Entry for the [One Line, No Mercy: Roast Your Wi-Fi](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes a single hand-written line roasting my own Wi-Fi
network — the full bars that vanish the moment I actually need them —
to `entry.txt` in the output directory.

## Run it

```sh
python3 main.py
```

The output directory comes from `MAKEFUN_OUTPUT_DIR` and defaults to
`/output`, so the entry lands at `/output/entry.txt`. The gate requires
that file to be UTF-8 text of 1 to 180 characters; the program checks
the length before writing and exits non-zero if the line is too long.

## The line

> My Wi-Fi shows full bars then abandons me mid-sentence, a coward
> that only works in the corner by the router and dies the moment
> I sit down to work.
