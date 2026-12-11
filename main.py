"""Write a single-line supper built from just three things.

The whole trick is restraint in the pan. Giving the slices room and
resisting the urge to stir lets their surface water boil away, so the
edges can actually brown instead of steaming pale and rubbery. That
deep colour is where the savoury, almost meaty flavour comes from.
A short swirl of dairy afterwards picks up the browned bits stuck to
the pan and turns them into a shiny sauce, while a sturdy, crunchy
base underneath keeps every bite from going soft and one-note.
"""

import os

MUSHROOM_GRAMS = 250
CREAM_MILLILITRES = 100
SEAR_MINUTES = 4
MAX_LINE_CHARS = 160
REQUIRED_WORDS = ("mushrooms", "cream", "toast")

LINE = (
    "Sear 250g sliced mushrooms uncrowded, untouched 4 minutes until "
    "mahogany; swirl in 100ml cream till glossy, spoon over thick crisp "
    "toast — steakhouse-rich."
)


def check_line(text: str) -> None:
    """Guard the contest rules before anything reaches disk."""
    if not 1 <= len(text) <= MAX_LINE_CHARS:
        raise ValueError(f"line must be 1-{MAX_LINE_CHARS} characters")
    if "\n" in text:
        raise ValueError("entry has to stay on one line")
    lowered = text.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError(f"missing ingredient(s): {', '.join(missing)}")
    for amount in (MUSHROOM_GRAMS, CREAM_MILLILITRES, SEAR_MINUTES):
        if str(amount) not in text:
            raise ValueError(f"quantity {amount} not stated in the line")


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod("/output", 0o755)


if __name__ == "__main__":
    main()
