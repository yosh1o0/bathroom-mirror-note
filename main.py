import os
from pathlib import Path

TEXT = (
    "Coffee hasn't kicked in and you still look like my favourite view. "
    "Go be brilliant — I'll handle the toothpaste cap."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
