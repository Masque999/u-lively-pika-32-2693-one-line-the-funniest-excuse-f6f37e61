"""Write the single funniest excuse for being late to work.

The contest asks for one line, at most 160 characters, judged
head-to-head against other excuses. This program writes that line
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output), then
reads it back and verifies it before exiting.
"""

import os
import sys

# The excuse itself. One line, well under the 160-character limit,
# and it blames neither traffic nor the alarm clock: the keys did it.
EXCUSE = (
    "I left early, but my house keys unionized, demanded weekends "
    "off, and hid until management negotiated."
)


def output_dir() -> str:
    """Return the directory the entry must be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    """Write entry.txt, verify it by reading it back, return 0."""
    text = EXCUSE.strip()
    if not text or "\n" in text:
        print("excuse must be one non-empty line", file=sys.stderr)
        return 1
    if len(text) > 160:
        print("excuse exceeds 160 characters", file=sys.stderr)
        return 1
    # The gate also wants 1 to 500 UTF-8 characters, not only
    # whitespace; the checks above already guarantee both, but say
    # so explicitly so a future edit cannot silently break them.
    if not (1 <= len(text) <= 500) or not text.split():
        print("excuse fails the entry gate", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if the line is not encodable

    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "entry.txt")

    payload = text + "\n"
    with open(target_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)

    with open(target_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {target_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
