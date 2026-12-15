"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to /output/entry.txt. The blend is
built only from the fragrance's public notes and is not the proprietary
formula: blackcurrant and pear on top, iris, jasmine and orange blossom
in the heart, praline, vanilla, patchouli and tonka bean at the base.
"""

import hashlib
import os

EXPECTED_BYTES = 774
EXPECTED_SHA256 = "e2a70a137780c332988ad5c0c5eb765ab3d6628698a674b625486475950a4458"

RECIPE = """Sweet Iris, Kitchen Batch - inspired by La Vie Est Belle (50 g)
An original home blend from its public notes only. Weigh fragrance oils
on a 0.1 g scale. Top: blackcurrant 1.0 g, pear 1.5 g. Heart: iris 1.5 g,
jasmine 1.5 g, orange blossom 1.0 g. Base: praline 1.5 g, vanilla 1.0 g,
patchouli 0.5 g, tonka bean 0.5 g. Perfumer's alcohol 40.0 g. Total
50.0 g, a 20% blend.
1. Pour alcohol into a glass bottle. 2. Add base, then heart, then top
oils, swirling 10 seconds after each. 3. Cap and macerate 14 days in a
dark cupboard, shaking once a day. 4. Rest 2 days, then decant into a
spray bottle. Pear sparkles over powdery iris and warm praline.
Patch test first: spray a little on your inner elbow, wait 24 hours, and
do not use it if the skin itches, reddens or stings.
"""


def main() -> None:
    data = RECIPE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(RECIPE) <= 800  # the gate's character cap
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
