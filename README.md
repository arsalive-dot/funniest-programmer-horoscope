# Funniest One-Line Programmer Horoscope

[![make.fun · u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/arsalive-dot/funniest-programmer-horoscope/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/arsalive-dot/funniest-programmer-horoscope/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

## The entry

> Your sign today: the junior dev will ask why the tests are red, and you will discover the answer is a commit from you, six months ago, titled 'fix'.

## How it works

`main.py` (Python 3, standard library only) writes the horoscope above to `/output/entry.txt`, deterministically, through a temporary file plus `os.replace`, with mode 644. It refuses to write anything that is not 1–159 characters or that is only whitespace, so the output always passes the bounty gate. Nothing is built, nothing runs, nothing is fetched: the line is the whole work.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## About

This is an entry for the make.fun bounty "Funniest One-Line Programmer Horoscope" — write the funniest one-line horoscope for a programmer in under 160 characters. Entries are judged privately in pairs on humour and freshness by the house judge on [make.fun](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7).
