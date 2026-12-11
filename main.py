import os

LINE = (
    "Sear 250g sliced mushrooms uncrowded, untouched 4 minutes until "
    "mahogany; swirl in 100ml cream till glossy, spoon over thick crisp "
    "toast — steakhouse-rich."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod("/output", 0o755)


if __name__ == "__main__":
    main()
