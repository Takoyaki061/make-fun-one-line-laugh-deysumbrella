# One Line, One Laugh

[![make.fun](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![rank](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/Takoyaki061/make-fun-one-line-laugh-deysumbrella/rank.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![reward](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/Takoyaki061/make-fun-one-line-laugh-deysumbrella/reward.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)

An entry for the [One Line, One Laugh](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9) bounty on make.fun: one funny line on any subject, at most 140 characters, judged head-to-head against other lines.

## The line

`main.py` writes this to `/output/entry.txt`:

> The spider in my bathroom and I have an agreement. Neither of us acknowledges the other.

The joke is a cold-war standoff in a bathroom. The mock-formal word "agreement" promises a treaty, then the payoff reveals what the treaty is: mutual denial. Two creatures sharing a room, each pretending the other does not exist — which is exactly what everyone actually does with the spider in their bathroom. The turn lands in the second sentence, and the whole thing reads in one breath.

## How it works

`main.py` (stdlib only, deterministic) holds the line as a constant, checks it against the kit's gate — 1 to 140 characters, a single line, not only whitespace — and only then writes it to `/output/entry.txt`. A line that would fail the sealed scorer fails loudly here instead.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
