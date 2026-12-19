"""Write an original DIY perfume recipe inspired by Libre."""

import re
from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume (16 g)
Lavender and orange blossom over warm vanilla: an original home blend, not a commercial copy.

Ingredients (grams):
14.00 perfumer's alcohol
0.60 lavender essential oil
0.35 sweet orange essential oil
0.25 neroli essential oil
0.40 vanilla CO2 extract
0.20 cedarwood essential oil
0.10 benzoin resinoid
0.10 distilled water

Steps:
1. Add oils, vanilla, and benzoin to a clean amber bottle.
2. Pour in alcohol and water, cap, and swirl for 1 minute.
3. Rest in a dark cupboard 10 days, shaking gently daily.
4. If cloudy, chill 2 hours and coffee-filter into a spray bottle. Label with the date.

Safety: Patch-test one drop on the inner elbow for 24 hours before wearing. Stop if irritation occurs; avoid eyes, broken skin, and flame."""

OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Check length, required sections, and that gram amounts total 16 g."""
    assert 1 <= len(entry) <= 800, len(entry)
    assert "Ingredients (grams):" in entry
    assert "Steps:" in entry
    assert "Patch-test" in entry
    amounts = [float(value) for value in re.findall(r"^(\d+\.\d+) ", entry, re.M)]
    assert len(amounts) == 8, amounts
    assert abs(sum(amounts) - 16.00) < 0.01, sum(amounts)
    for step in range(1, 5):
        assert f"\n{step}. " in entry


def main() -> None:
    validate(ENTRY)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")

    saved = OUTPUT.read_text(encoding="utf-8")
    assert saved == ENTRY
    assert 1 <= len(saved) <= 800

    print(saved)


if __name__ == "__main__":
    main()
