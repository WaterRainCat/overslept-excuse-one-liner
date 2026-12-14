#!/usr/bin/env python3
"""Write the oversleeping excuse to entry.txt in the output directory.

Output goes to $MAKEFUN_OUTPUT_DIR when that variable is set to a
non-blank value, otherwise to /output. The file is produced atomically:
the text lands in a temporary file in the same directory, is flushed to
disk, chmodded 0644, and renamed over entry.txt. Standard library only.
"""

import os
import tempfile

MAX_CHARS = 120

# Final line, chosen in IDEA.md (99 of 120 allowed characters).
LINE = (
    "Sorry I overslept — my dream ran long, and I stayed through the "
    "credits for the post-credits scene."
)


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1-{MAX_CHARS} characters")


def main() -> None:
    check(LINE)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(LINE + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, destination)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
