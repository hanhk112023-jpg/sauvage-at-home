"""One DIY recipe that rebuilds the Sauvage scent at home.

Bergamot sparkle on top, pepper and lavender in the heart,
ambroxan warmth underneath: proportions first, poetry second.
"""

import os
import sys

RECIPE = (
    "Sauvage-inspired, 30 ml at 15%: in a glass vial mix 0.9 ml Calabrian "
    "bergamot oil, 0.45 ml Sichuan pepper CO2, 0.6 ml lavender oil, 0.3 ml "
    "star anise oil, 0.9 ml ambroxan (10% in DPG), 0.45 ml vanilla absolute "
    "(10% in DPG) and 0.9 ml Hedione; top to 4.5 ml with perfumer's alcohol, "
    "shake, macerate dark and cool for 14 days, shaking daily, then add alcohol "
    "to 30 ml and rest 3 more days. Patch-test first, keep away from flame "
    "(alcohol is flammable), blend ventilated, store sealed away from sun; "
    "skip if pregnant or sensitive to fragrance allergens."
)
MAX_LENGTH = 1000


def ensure_fits(text: str) -> None:
    """The recipe must be real (non-blank) and within the cap."""
    if not text.strip():
        raise ValueError("recipe is blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"recipe is {len(text)} chars, max {MAX_LENGTH}")


def store(text: str) -> None:
    """Persist the recipe for grading; filesystem trouble only warns."""
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as sink:
            sink.write(text + "\n")
        try:
            os.chmod(destination, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: failed to write {destination}: {err}", file=sys.stderr)


def main() -> int:
    ensure_fits(RECIPE)
    store(RECIPE)
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
