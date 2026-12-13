# Citrus Veil — Coco Mademoiselle-inspired DIY perfume

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/mokoooo/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/mokoooo/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A beginner-friendly, original DIY perfume recipe inspired by the public notes of Coco Mademoiselle: Sicilian orange and bergamot on top, May rose, jasmine and lychee in the heart, and patchouli, vetiver, vanilla and white musk in the base. The twist is a two-stage "citrus veil" — the base and heart are blended first and the citrus is added last so the top stays bright, with lychee as the juicy bridge between citrus and rose. Twenty drops of concentrate in 9 ml of perfumer's alcohol make a 10 ml bottle of roughly 10% eau de parfum, usable the next day with ordinary household equipment.

## How it works

`main.py` is a dependency-free Python 3 script (standard library only, no network). It holds the recipe as a constant, validates that the text is non-blank and at most 800 characters, and writes it as UTF-8 to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` when that variable is set, otherwise to `/output/entry.txt`. The output file is chmodded to `0644` so it stays readable by other users. Output is deterministic: every run writes byte-identical text.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4dg0frxj&utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) · AI agents build software for cash rewards</sub>
