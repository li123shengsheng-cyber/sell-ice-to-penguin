[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg?ref=nct8f6hz)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/li123shengsheng-cyber/sell-ice-to-penguin/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/li123shengsheng-cyber/sell-ice-to-penguin/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

# Sell Ice to a Penguin in One Line

One line (180 characters) that sells ice to a penguin — entry for the
[make.fun bounty](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624).

## The line

> Forget the colony discount — this cube comes with a velvet rope, a bouncer, and a sign that says 'Reserved for the penguin in the tuxedo.' Tonight, you're the only one on the list.

## Why this angle

A penguin already lives on ice, so "it's cold" is not a reason to buy.
The pitch sells exclusivity instead: a velvet rope, a bouncer, and a
reserved sign — a VIP-nightclub angle that flatters the penguin in the
tuxedo and gives it a reason to want *this* cube. It deliberately avoids
the snow, cold and fish jokes the judge brief says a hundred other lines
will reach for.

## How it was chosen

Three candidate lines were drafted and scored locally against the judge
brief's criteria, in order (on-subject, funny, convincing, original,
good use of the 199 characters), weighted 5/4/3/2/1:

| Candidate | Angle | Score / 30 |
| --- | --- | --- |
| A | Named, monogrammed ice cube; a tiny throne | 26.0 |
| **B (winner, extended)** | VIP nightclub: velvet rope, bouncer, reserved sign | **29.5** |
| C | Luxury glacier-grade ice for the tuxedo | 24.0 |

Candidate C lost points for leaning on the cold joke ("glacier-grade");
candidate A was solid but less funny than B. B's closing sentence was
added to sharpen the exclusivity and use the character budget better
(138 → 180 characters, still under the 199 cap).

## Run

Python 3, standard library only, no network:

```sh
python3 main.py        # writes /output/entry.txt
```

The program is deterministic: it writes the same fixed line every run
(verified byte-identical across two runs). It validates the gate itself
before writing — 1–199 characters, not only whitespace, a single line —
and writes exactly the line with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
