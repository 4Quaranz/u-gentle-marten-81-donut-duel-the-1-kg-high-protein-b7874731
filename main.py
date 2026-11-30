"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Standard library only; fully deterministic: the same
bytes are written on every run.

Formula (baker's percentage on 1000 g flour): milk 50%, sugar 12%,
salt 1.5%, instant yeast 1.0%, egg 10%, butter 9%. Frying at 175 C,
60-90 seconds per side; bulk proof 60-90 minutes, final proof
30-45 minutes. Yields about 28 donuts of ~65 g dough each.
"""

import os

RECIPE = """THE 1 KG HIGH-PROTEIN DONUT
Flour 1000 g high-protein, sugar 120 g, salt 15 g, instant yeast 10 g, eggs 2 (100 g), warm milk 500 ml (38 C), butter 90 g.
1. Mix flour, sugar, salt and yeast. Add eggs and milk; knead 10 min until smooth.
2. Add butter; knead 8 min until elastic and paper-thin when stretched.
3. Cover; proof 60-90 min at 27-30 C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings with 3 cm holes. Proof 30-45 min until puffy; a light poke springs back slowly.
5. Fry 3-4 at a time at 175 C, 60-90 sec per side, until deep golden. Drain on a wire rack.
Glaze A - vanilla: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts.
Glaze B - chocolate: 120 g dark chocolate + 40 g butter, melted; dip and sprinkle.
Tips: 1) Hold oil at 175 C: cooler oil soaks in grease, hotter oil burns the outside and leaves raw centers. 2) Never rush proofing: under-proofed donuts stay dense and heavy. 3) Eat the same day; store airtight with a paper towel to stay soft.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {OUTPUT_PATH}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
