"""Write the one-sentence ramen recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Simmer 1L chicken stock 20 min with ginger, garlic, mushrooms; whisk in "
    "2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil; boil 85g noodles 3 min; add "
    "soft egg, scallions, chilli oil; pre-warm the bowl first."
)
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
