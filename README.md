# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/huahhhas/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/huahhhas/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A tiny stdlib-only Python program that writes one crisp home cold brew
concentrate recipe (179 characters, inside the 180-character gate) to
`/output/entry.txt`:

> 3-min prep: 100g coarse sea-salt coffee+800g cold water (1:8) in jar; stir 10s, steep 16h at 20C; paper-filter, don't squeeze; dilute 1:1 water. Secret: 0.5g salt cuts bitterness.

The formula is built for ratio precision and repeatability: exact grams
(100g coffee to 800g water, 1:8), a sea-salt coarse grind cue, a 10-second
stir, a 16-hour steep at 20C, paper filtering without squeezing the grounds,
a 1:1 dilution, and a quantified pro secret — 0.5g of salt to cut bitterness.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry against the gate (1–180 characters, not only
white space, required recipe elements present) before writing it.

## License

MIT
