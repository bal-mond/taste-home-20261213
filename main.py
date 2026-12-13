#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Judge weighs, in order: (1) most mouth-watering read; (2) humour;
(3) how specific and doable the one trick is. The line must name
a dish and the single trick that makes it taste like home.
Gate: 1-200 characters.

Candidates drafted and judged against those criteria:
 1. "Mum's chicken soup: simmer the carcass with a burnt onion
    half and a parmesan rind, tear the meat back in with your
    fingers — the broth tastes like being forgiven."
    -> Sensory (burnt onion, torn meat), one concrete trick a
    reader can do tonight, and the last clause is the emotional
    flavour every 'tastes like home' line is reaching for.
 2. "Dad's fried rice: day-old rice, a screaming-hot pan, and
    soy sauce poured around the edge so it caramelises before
    it ever touches the grains." -> Very doable and vivid, but
    it reads like a cooking tip, not like home.
 3. "Grandma's tomato sauce: one whole peeled onion simmered in
    the pot and fished out at the end, sweetening everything
    without ever being seen." -> Specific and gentle, yet the
    humour is missing and the mouth-watering pull is mild.
 4. "Auntie's beef stew: a spoon of instant coffee and the heel
    of yesterday's bread crumbled in to thicken — nobody asks
    what the secret is twice." -> Funny and specific, but coffee
    plus bread is two tricks, and the brief says one.
 5. "Mum's mashed potatoes: warm the milk in the pan the butter
    melted in, and never let a cold spoon near them."
    -> Homely, but mashed potato lines will crowd the field.
 6. "Sunday roast gravy: deglaze with the potato water, not
    wine — starch, salt and memory in one jug."
    -> 'Memory in one jug' is pretty, not mouth-watering.
 7. "Dad's omelette: beat the eggs with a fork until they sigh,
    butter foaming, fold once and slide it out still trembling."
    -> Lovely texture words, but the trick is technique, and
    the home feeling never quite arrives.
 8. "Grandma's lentil soup: finish with lemon and the crispy
    onion oil from the top of the pan, poured over at the
    table so it crackles." -> Crackle is a great sound; still,
    it loses the warmth contest to candidate 1.

Pick: candidate 1. Burnt onion and a parmesan rind are the kind
of specific, slightly odd details a judge remembers, tearing
meat with fingers is pure home-kitchen body language, and
'tastes like being forgiven' gives the humour and the heart in
four words.

Revision: the line is 163 of the 200 characters allowed. The
spare budget was offered to 'golden' and 'slowly' and refused
both — adjectives would soften the recipe's authority, and the
trick (burnt onion, parmesan rind, torn meat) should read like
instructions whispered by someone who has made it a hundred
times, not like a menu description.
"""

import os

LINE = (
    "Mum's chicken soup: simmer the carcass with a burnt onion half "
    "and a parmesan rind, tear the meat back in with your fingers — "
    "the broth tastes like being forgiven."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
