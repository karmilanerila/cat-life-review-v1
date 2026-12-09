"""Cat's one-line review of its human's life choices.

Writes exactly one line (160 chars) to /output/entry.txt.
Deterministic: same bytes on every run. No dependencies beyond
the standard library.
"""

import os
import sys

LINE = (
    "He quit his job to 'follow his passion' and now passion pays in "
    "kibble I never see. I have filed 214 complaints with the empty "
    "bowl. It rules in my favor daily."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    """Return the entry text, or raise ValueError if it breaks the gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry is empty or only whitespace")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(cleaned), MAX_CHARS)
        )
    if len(cleaned.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry is over %d bytes" % MAX_CHARS)
    return cleaned


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        sys.stderr.write("invalid entry: %s\n" % exc)
        return 1

def write_entry(text: str, out_dir: str) -> str:
    """Write the entry file and verify it by reading it back.

    Writes directly with open("wb") + chmod 0644 (no tempfile: the
    collector runs as another user and must be able to read the file).
    Returns the path written.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (text + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise IOError("read-back mismatch on %s" % path)
    return path


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        sys.stderr.write("invalid entry: %s\n" % exc)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        path = write_entry(text, out_dir)
    except OSError as exc:
        sys.stderr.write("could not write entry: %s\n" % exc)
        return 1

    sys.stdout.write("wrote %s (%d chars)\n" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
