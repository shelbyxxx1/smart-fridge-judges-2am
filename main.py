import os
from pathlib import Path

LINE = (
    "Family, fourth opening at 2 AM: our 'just water' volunteer "
    "is eating shredded cheese by the handful again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
