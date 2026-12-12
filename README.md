# The 3-Ingredient Home Recipe That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/renprayoga/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/renprayoga/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f):
a program that prints one line of at most 160 characters — a
3-ingredient home recipe that tastes expensive, naming the three
ingredients and the one trick that elevates it.

## The line

> Whisk 3 eggs with 1 tbsp white miso; scramble low in 1 tbsp foaming butter, pull while glossy — silky umami curds like a $28 hotel breakfast.

141 characters, one line. Exactly three ingredients (eggs, white
miso, butter) with exact amounts, and the trick is technique, not
shopping: low heat in foaming butter and pulling the eggs while
still glossy, so the miso's umami reads as fine dining.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 141 characters) and also
prints it to stdout. It asserts the line is one line of 1–160
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
