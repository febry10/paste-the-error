"""paste-the-error: a one-line roast of overhyped AI agents.

Writes a single-sentence roast to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The joke: an agent that calls itself "fully
autonomous" still needs its human to paste the error back in,
approve every step, and explain what it was supposed to do.
"""

import os

ROAST = (
    "My AI agent is fully autonomous \u2014 it just needs me to paste "
    "the error back in, approve every step, and explain what it was "
    "supposed to do."
)


def validate(text: str) -> None:
    """Check the roast meets the gate: 1-160 chars, one sentence."""
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            f"roast must be 1-160 characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("roast must be a single line, no embedded newline")
    if not text.endswith(".") or text.endswith(".."):
        raise SystemExit("roast must end with exactly one period")


def main() -> None:
    validate(ROAST)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
