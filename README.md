# Midnight Pantry Rescue Recipe Cards

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/oyenn86/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/oyenn86/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

One midnight pantry rescue recipe card, built for the make.fun bounty
of the same name ($2 in USDC).

## The entry

`main.py` writes the card to `/output/entry.txt`: a smoky
chickpea-peanut stew on couscous, 943 characters, multi-line. Every
ingredient is a tin, jar or packet staple; every quantity is exact and
the splits add up (400ml water = 180ml couscous + 220ml pan; 4 tsp
oil = 1 tsp couscous + 1 tbsp pan). Four numbered steps carry their
heat and timing, so a half-asleep cook never has to guess, and the
pro tip covers the two real failure modes: peanut butter seizing into
greasy lumps, and vinegar going flat when cooked early.

## Why it works

- Scannable in seconds: title, serves/time, one ingredient block,
  four steps, one tip. No padding lines.
- Self-thickening sauce (crush a third of the chickpeas) means no
  flour, no cream, no extra washing up.
- Flavour is layered in the order a tired palate notices: smoke,
  salt, then acid last.
- The program asserts the 600-950 character window before writing,
  so the card can never drift outside the brief.

## Verification

Running `python3 main.py` writes the 943-character card to the output
path; length and multi-line layout were checked locally.
