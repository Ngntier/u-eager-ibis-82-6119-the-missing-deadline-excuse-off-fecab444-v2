"""Entry for make.fun's The Missing Deadline Excuse-Off.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

EXCUSE = "Sorry I'm late \u2014 I spent all night confidently refactoring a file that never existed, then opened a bug report against myself for deleting it."


def check_gate(text):
    """Self-check mirroring the sealed gate: 1-200 chars, one sentence, <=30 words."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text.split()) <= 30, "entry must be at most 30 words"
    assert text.strip().endswith(".") and text.count(".") == 1, "entry must be one sentence"
    assert text.strip(), "entry must not be only whitespace"


def main():
    check_gate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
