"""One short DIY perfume recipe in the spirit of Coco Mademoiselle.

Writes the winning recipe to /output/entry.txt.
"""

import os

TEXT = (
    "Build this Coco Mademoiselle-inspired perfume backwards \u2014 base first, top last \u2014 in a 30 ml spray bottle.\n"
    "1. Pour in 25 ml vodka. 2. Base: 4 drops patchouli, 3 vetiver, 4 vanilla extract, 2 white musk oil. "
    "3. Heart: 3 drops May rose, 3 jasmine, 1 teaspoon lychee syrup. 4. Top: 6 drops Sicilian orange, 4 bergamot. "
    "5. Shake hard for 30 seconds, then leave it on a sunny windowsill for one afternoon \u2014 no weeks of maceration. "
    "6. Spray once on a paper strip: orange first, rose and lychee in the middle, vanilla musk at the end. "
    "If the orange shouts, add 5 ml vodka and shake again."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts 1-800 characters.
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()
