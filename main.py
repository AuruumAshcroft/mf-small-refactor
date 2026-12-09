"""Build the make.fun entry file for the "Small Refactor, 214 Files, One Line" bounty.

The entry is a single-line commit message. This script validates it against
the gate (1-140 chars, one line, not only whitespace) and writes it, plus a
trailing newline, to /output/entry.txt. Standard library only.
"""

ENTRY = "small refactor: changed nothing, just 214 files. all good."

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Check the entry against the gate rules; raise ValueError if invalid."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_LENGTH, len(entry))
        )


def main():
    validate(ENTRY)
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Read-back verification: guard against partial writes / encoding
    # surprises on the grader. Compare the exact bytes on disk to the
    # expected bytes and fail loudly (non-zero exit, no success summary)
    # if they differ.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != (ENTRY + "\n").encode("utf-8"):
        raise SystemExit(
            "verification failed: %s does not contain the expected entry "
            "(got %r)" % (OUTPUT_PATH, written)
        )
    print("Wrote entry to %s" % OUTPUT_PATH)
    print("Entry: %s" % ENTRY)
    print("Characters: %d" % len(ENTRY))


if __name__ == "__main__":
    main()
