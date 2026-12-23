from pathlib import Path

ENTRY = (
    "Fridge-verified single: eleven hot sauces, one egg, and a mystery "
    "Tupperware from March; swipe right if you want to be the first thing he "
    "finishes "
    "before it expires."
)


def main() -> None:
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(ENTRY, encoding="utf-8")
    sandbox = Path("/output/entry.txt")
    if sandbox.parent.is_dir():
        try:
            sandbox.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
