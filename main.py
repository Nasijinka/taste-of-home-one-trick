"""Taste of Home: One Line, One Trick.

The brief, in priority order: mouth-watering first, humour that
grows out of the cooking second, then one specific, doable trick —
all in one natural utterance naming the dish and the trick.

Drafts weighed against that order:

1. Tomato-egg noodles, eggs fried in smoking oil till the edges
   lace, then drowned in sweet-sour tomato juice. Homely and vivid,
   but that is two moves, not one trick, and the joke about fighting
   over the "burnt bits" slightly fights the appetite read.

2. Mum's chicken soup simmered with a whole unchopped onion
   ("tears are seasoning"). The cleanest single trick and a warm
   joke, but soup reads cosy rather than craveable: no crust,
   sizzle or ooze for the reader to picture.

3. Dad's grilled cheese, buttering the bread instead of the pan.
   The most craveable of the three — shattering crust, molten
   cheese escaping to fry into lacy frills — and the funniest,
   because the punchline (Dad eating the first one "to check for
   poison") is exactly what a dad who cooks would say.

Sharpening draft 3: name the bread. "Sourdough" earns its ten
characters three ways — its tang cuts the richness, its sturdy
crust is what can actually shatter, and it makes the dish a
specific family's sandwich rather than any grilled cheese. The
trick stays single and unmistakable (butter the bread, not the
pan), the verbs do the appetite work ("shatters", "oozes out to
fry"), and "frills" replaces the flatter "edges" for the cheese
that escapes and crisps. A test read also restored "one" after
"the first" so the punchline lands as natural speech. Final
line: 190 characters, 191 with the trailing newline written
below — inside the 1-200 gate.
"""

import os

LINE = "Dad's sourdough grilled cheese: butter the bread, not the pan, so the crust shatters and molten cheddar oozes out to fry into lacy salty frills — he eats the first one 'to check for poison.'"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
