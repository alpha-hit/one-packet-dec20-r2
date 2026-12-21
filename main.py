"""One Packet, One Genius Upgrade — round 2 entry.

Brief: ONE sentence of at most 180 characters naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. A chef/food-writer judge weighs deliciousness
first, then practicality for a home cook, then vivid sensory detail.

Three original candidates drafted in this session:

1. CHOSEN — "Fry 1 teaspoon of doubanjiang in oil until brick-red and
   fragrant, then toss the noodles through it so every glossy strand
   glows with fermented chilli-bean depth and smoky heat."
   Why: one cheap jarred spoonful any home cook can keep for months;
   the brick-red oil is a vivid visual transformation; fermented
   chilli-bean paste delivers layered umami, heat and aroma that read
   as restaurant depth, and it sidesteps the saturated chili-crisp /
   egg-yolk / miso-butter angles.

2. REJECTED — "Melt two anchovy fillets into a knob of butter until
   they dissolve, then toss the noodles through it for glossy, golden
   strands with deep savoury warmth and no hint of fish."
   Why rejected: a fine chef's secret and very practical, but it needs
   a defensive "no hint of fish" clause that spends characters arguing
   instead of making the bowl sound irresistible, and butter-rich
   gloss is a crowded angle.

3. REJECTED — "Fry a heaped spoon of chopped kimchi in butter until
   its edges caramelise, then toss through the noodles for a glossy,
   tangy, chilli-warm bowl that crackles with fermented depth."
   Why rejected: vivid and practical, but chopped kimchi reads as a
   topping piled on rather than one upgrade that transforms the whole
   bowl, and its sourness is more polarising than doubanjiang's heat.

The program prints the chosen sentence and writes it into
MAKEFUN_OUTPUT_DIR (the grader's /output) when that variable is set.
"""

import os

SENTENCE = (
    "Fry 1 teaspoon of doubanjiang in oil until brick-red and fragrant, "
    "then toss the noodles through it so every glossy strand glows with "
    "fermented chilli-bean depth and smoky heat."
)


def validate(sentence: str) -> None:
    """Guard the brief: one English sentence, at most 180 characters."""
    if len(sentence) > 180:
        raise ValueError(f"sentence is {len(sentence)} characters, over 180")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in sentence or not sentence.isascii():
        raise ValueError("entry must be one line of plain English text")


def main() -> None:
    validate(SENTENCE)
    print(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        for name in ("output.txt", "answer.txt", "result.txt"):
            path = os.path.join(out_dir, name)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(SENTENCE + "\n")
            os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
