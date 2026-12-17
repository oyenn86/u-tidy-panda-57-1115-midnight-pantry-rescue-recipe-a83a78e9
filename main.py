"""Midnight Pantry Rescue Recipe Cards.

Writes one midnight pantry rescue recipe card to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

The card is a smoky chickpea-peanut stew on couscous: everything comes
from tins, jars and packets a tired cook already has, every quantity
is exact (the 400ml of water splits 180ml couscous / 220ml pan, the
4 tsp of oil splits 1 tsp couscous / 1 tbsp pan), each step carries
its heat and timing, and the pro tip covers the two things that
actually go wrong at midnight -- peanut butter seizing into greasy
lumps and vinegar going flat when cooked early.
"""

import os

CARD = """MIDNIGHT CHICKPEA-PEANUT STEW
Serves 1 - 15 min, one pan

Need: 240g drained tinned chickpeas; 120g couscous; 2 tbsp peanut
butter; 4 tsp oil; 1 tsp smoked paprika; 1/2 tsp each cumin, chilli
flakes; 1 tbsp soy sauce; 1 tsp vinegar; 1/2 tsp sugar; salt;
400ml just-boiled water.

1. Couscous + pinch of salt in a bowl, 180ml boiling water over,
cover 5 min; fork through with 1 tsp oil.
2. Pan, medium-high: 1 tbsp oil, paprika, cumin, chilli. Stir
20 sec till dark red - longer and they burn.
3. Chickpeas + 220ml boiling water in. Simmer 4 min, crushing a
third with a spoon so the sauce thickens itself.
4. Whisk peanut butter, soy, sugar, vinegar with 3 tbsp hot pan
liquid till glossy; stir back, simmer 1 min. Taste: smoky, salty,
then sharp - fix with salt/vinegar. Serve on couscous.

Pro tip: whisking peanut butter with hot liquid first stops it
seizing into greasy lumps; vinegar last stays bright, cooked
early its acid goes flat.
"""


def main() -> None:
    # The brief asks for 600-950 characters with a strict 1000 cap;
    # fail loudly here rather than ship a card outside the window.
    assert 600 <= len(CARD) <= 950, f"card is {len(CARD)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
