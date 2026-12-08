import os
from pathlib import Path

LINE = (
    "My human waters me only after I droop, then floods me with guilt. "
    "I've learned to faint for attention. Works every time."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
