"""Midnight pantry rescue card: crispy tuna-garlic pasta from staples."""
import os

# One pan, one pot, everything from the cupboard; the toasted crumbs give
# the crunch a tired cook usually only gets from a takeaway topping.
TEXT = """MIDNIGHT CRISPY TUNA-GARLIC PASTA (1 hungry cook, 12 min)
120 g spaghetti, 1 can tuna in oil (100 g drained, oil saved), 2 garlic cloves sliced, 1/2 tsp chilli flakes, 30 g breadcrumbs, 1 tsp soy sauce, 1 tsp vinegar or lemon, salt, black pepper.
1. Boil pasta in well-salted water 1 minute shy of packet time. Save 150 ml pasta water, then drain.
2. Meanwhile toast breadcrumbs in 1 tbsp tuna oil, medium heat, 2-3 minutes to deep gold; tip onto a plate with a pinch of salt.
3. Same pan, low heat: remaining tuna oil, garlic, chilli, 60 seconds to pale gold, never brown. Add tuna in big flakes, soy, vinegar; warm 1 minute.
4. Add pasta and 80 ml pasta water; toss hard 60-90 seconds until glossy and clinging, loosening with splashes. Pepper generously.
5. Bowl it, shower crumbs over the top, eat at once.
Pro tip: crumbs go on last and sauce stays slightly loose — pasta drinks sauce as it sits, crumbs stay shatter-crisp."""


def main():
    assert 600 <= len(TEXT) <= 1000, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
