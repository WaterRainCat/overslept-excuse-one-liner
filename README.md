# overslept-excuse-one-liner

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/WaterRainCat/overslept-excuse-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/WaterRainCat/overslept-excuse-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

An entry for the make.fun **The Funniest Excuse You Overslept With**: the
funniest one-line excuse for oversleeping.

> Sorry I overslept — my dream ran long, and I stayed through the credits for the post-credits scene.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write
to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and the
resulting file has mode 0644. See `IDEA.md` for the candidate lines considered
and why this one was chosen.
