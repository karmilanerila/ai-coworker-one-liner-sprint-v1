# SPDX-License-Identifier: MIT
"""Write the one-line entry for the AI Coworker One-Liner Sprint.

The program is deliberately tiny and deterministic: it holds the chosen
line as a constant, checks it against the contest gate (UTF-8 text of
1 to 120 characters, not only white space), and writes it to
entry.txt inside the output directory the harness provides.
"""

import os
import sys

# The entry: a specific scene (214 apologies in one day), a mechanism
# that keeps working (the 215th apology is for apologizing), and a
# second beat that lands the consequence (HR now has a form for it).
LINE = (
    "My AI coworker apologized 214 times today; the 215th was for "
    "apologizing, and HR now has a form for it."
)

MAX_CHARS = 120


def output_directory():
    """Return where entry.txt belongs.

    The harness sets MAKEFUN_OUTPUT_DIR; when it is absent (a local
    run by hand) fall back to the conventional /output location.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_line(text):
    """Mirror the sealed gate so a bad line fails loudly, locally."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, cap is %d" % (len(text), MAX_CHARS))
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def write_entry(directory, text):
    """Write entry.txt as plain bytes with world-readable mode.

    Writing directly (no temporary file) keeps the mode predictable
    for the collector that reads the output afterwards.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    line = check_line(LINE)
    write_entry(output_directory(), line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
