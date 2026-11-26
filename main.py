"""Write the smart speaker's apology to /output/entry.txt.

One line, at most 140 characters: the apology a smart speaker gives its
owner after it mishears them. Standard library only.
"""

import os

LINE = "Sorry \u2014 I heard 'dim the lights' as 'email the landlord,' and he has already replied."


def resolve_output_path():
    """Resolve where entry.txt goes, without relying on the cwd."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = LINE
    if not line.strip() or not 1 <= len(line) <= 140:
        raise SystemExit("entry must be 1..140 non-blank characters")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    # Read-back verification guard: the bytes on disk must be exactly the
    # intended line, or the run fails loudly instead of submitting a
    # truncated or altered entry.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise SystemExit("read-back mismatch: entry.txt differs from LINE")


if __name__ == "__main__":
    main()
