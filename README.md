# Price Gap Monitor

Compares prices for the same event on Kalshi and Polymarket US, to see whether a gap remains after fees. No trades are placed and no money is used.

## Current comparison
Whether the Fed raises rates at its January 2027 meeting:
- Kalshi: "No" on the upper bound being above 4.25%
- Polymarket US: "Yes" on a 25 bps hike and on a 50+ bps hike

## How it works
- `first_pull.py` pulls live ask prices, estimates fees for 100 sets and saves the result to a CSV file
- `monitor.py` runs that check every 15 minutes
- `rules.py` prints Kalshi's settlement rules

## How to run
    py -m pip install requests
    py monitor.py

## What I found so far
In my first fee-adjusted check, 100 sets would have lost $7.15.

The two sides are not identical. Kalshi settles on the rate level, while Polymarket settles on the change made at the meeting. An emergency rate move or a long postponement could make them disagree.

## Limitations
- Fee rates came from third-party sites
- Does not check how many contracts are available
- Deposit fees and cash tied up are not included

## Tools
Python, built with help from Claude (AI).

Early results

In checks over about 45 minutes on December 27, both Fed pairs lost money after estimated fees: $1.29 (50+ hike) and $3.99 (any hike) per 100 sets. Prices for these pairs did not produce a profitable gap. This is a very short sample.
![Chart](chart.png)
