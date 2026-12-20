#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

make.fun slug:
u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26

Writes exactly one short message to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output
(the grader sandbox). The text is a constant, so the program is
deterministic by construction: run it twice and the two outputs
are byte-identical. Standard library only; no network.

The line works by pricing the next message: typing again means
volunteering to perform the whole heated thread, out loud, for
the one audience nobody wants. Silence becomes the cheapest move
in the chat, which is what ends the argument.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Next person to type volunteers to read this whole thread "
    "aloud to all our mothers. In their customer-service voice."
)
MAX_CHARS = 280  # brief gate: 1-280 chars, UTF-8
MAX_WORDS = 25  # brief cap: at most 25 words


def validate(text: str) -> None:
    """Check the message against the brief's hard limits."""
    if not text.strip():
        raise ValueError("message must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"message is {len(text)} chars, cap is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            f"message is {len(text.split())} words, cap is {MAX_WORDS}"
        )
    text.encode("utf-8")  # must be encodable for the output gate


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    # The grader may run as a different user than the writer; make
    # sure the output is world-readable regardless of umask.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
