from decimal import Decimal
from pathlib import Path

INGREDIENTS_G = {
    "perfumer's alcohol": Decimal("25.5"),
    "vanilla": Decimal("1.2"),
    "black coffee": Decimal("1.0"),
    "jasmine": Decimal("0.6"),
    "orange blossom": Decimal("0.5"),
    "pear": Decimal("0.4"),
    "pink pepper": Decimal("0.3"),
    "patchouli": Decimal("0.3"),
    "cedar": Decimal("0.2"),
}

REQUIRED_NOTES = (
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
)


RECIPE = """Midnight Espresso — Dark-roasted black coffee over warm vanilla and luminous white flowers.

Batch: 30.0 g total (15% Eau de Parfum)
- Perfumer's alcohol (95%): 25.5 g
- Vanilla: 1.2 g
- Black coffee: 1.0 g
- White flowers (jasmine): 0.6 g
- White flowers (orange blossom): 0.5 g
- Pear: 0.4 g
- Pink pepper: 0.3 g
- Patchouli: 0.3 g
- Cedar: 0.2 g

Steps:
1. Weigh all 8 fragrance oils (4.5 g) into a clean glass bottle; swirl gently.
2. Add 25.5 g perfumer's alcohol (total 30.0 g) and cap tightly.
3. Macerate in a cool, dark place for 2-4 weeks, swirling every few days, then cure 48 hours after filtering if needed.

Safety: Dilute to <=15% as above. Patch-test 1 drop on inner forearm and wait 24 hours before wearing; avoid eyes and broken skin."""


def validate_recipe(text: str) -> None:
    """Verify length limit, exact batch weight, and presence of all 8 notes."""
    assert len(text) <= 1000, f"Recipe too long: {len(text)} chars"
    assert sum(INGREDIENTS_G.values()) == Decimal("30.0"), "Batch grams must sum to 30.0"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"Missing required note: {note}"


def main() -> int:
    validate_recipe(RECIPE)
    print(RECIPE)
    out_path = Path("/output/entry.txt")
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(RECIPE + "\n", encoding="utf-8")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
