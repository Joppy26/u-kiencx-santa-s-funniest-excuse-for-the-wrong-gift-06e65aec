import os
from pathlib import Path

ENTRY = "Ho ho ho! The elves gift-wrapped your PS5 as socks, then bribed Donner with carrots to eat the receipt and the naughty list."


def main() -> None:
    if len(ENTRY) > 140:
        raise ValueError(f"ENTRY exceeds 140 characters: {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
