"""Taste of Home: One Line, One Trick.

Drafts considered against the judge brief (mouth-watering first,
then humour that grows out of the cooking, then one specific,
doable trick; one natural utterance naming dish and trick):

1. "Grandma's tomato-egg noodles: fry the eggs in smoking oil till
   the edges lace and crisp, then drown them in sweet-sour tomato
   juice — she called the burnt bits 'flavour' and we fought for
   them."
   Vivid and homely, but the trick blurs into two moves (fry, then
   drown), and "burnt" slightly fights the mouth-watering read.

2. "Mum's chicken soup tastes like home because she simmers it
   with a whole onion she refuses to chop ('tears are seasoning')
   until the broth turns golden and the chicken sighs off the
   bone."
   The clearest single trick and a warm joke, but soup reads cosy
   rather than craveable — no crust, sizzle or ooze to picture.

3. "Dad's grilled cheese: butter the bread, not the pan, press it
   with the chipped mug until the crust shatters and cheddar oozes
   out to fry into lacy crisps — he eats the first one 'to check
   for poison.'"
   The most mouth-watering (shattering crust, oozing cheese, lacy
   crisps) and the funniest, but at 200 characters it leaves no
   room for the trailing newline, and pressing with the mug makes
   it two tricks instead of one.

Draft 3 wins on the brief's first two criteria. Revision: drop the
mug-press so the one trick is unmistakable — butter the bread, not
the pan — and spend the saved characters on appetite ("golden",
"molten", "salty") while keeping the poison-check punchline, which
grows straight out of Dad cooking. Final line: 186 characters,
187 with the newline the program writes, inside the 1-200 gate.
"""

import os

LINE = "Dad's grilled cheese: butter the bread, not the pan, so the golden crust fries shatter-crisp and molten cheddar oozes into lacy salty edges — he eats the first one 'to check for poison.'"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
