# Instant Noodles Yelp Review

[![make.fun](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/hiepbui91/instant-noodles-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/hiepbui91/instant-noodles-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A one-line Yelp review written by a packet of instant noodles about the
person cooking it at 2 a.m. instead of sleeping — complete with a star
rating, the specific details of the night, and a closing twist.

> ★★☆☆☆ Third time this week he boiled me at 2 a.m. beside an unwashed mug, whispering to homework due at 9; I came with flavor packets, yet somehow I'm the only one here with a plan.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

This writes the single line (at most 199 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`.
The program is deterministic and uses no network access.
