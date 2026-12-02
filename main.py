"""Write one validated excuse line to the configured output directory.
The chosen line gives the thumb a concrete failure point inside the message.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "My thumb fell asleep mid-paragraph two."
CHAR_LIMIT = 280


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-worst-k-a512a707-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt does not contain the selected excuse")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain 1 to 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must contain exactly one line")
    if text.endswith("\n"):
        raise ValueError("entry.txt must not end with a newline")
    if text != text.strip():
        raise ValueError("entry.txt must have no leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
