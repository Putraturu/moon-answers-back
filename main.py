import os
from pathlib import Path

LINE = "Four billion years and still you wish, howl, promise me the moon. Bold of you to promise me to me."


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
