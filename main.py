#!/usr/bin/env python3
"""Deterministic entry writer.

The whole job here is tiny on purpose: put one fixed sentence where the
judge expects to find it, byte for byte, every single run. Nothing is
read from the environment, nothing is fetched, and nothing varies
between executions, which keeps the submitted text identical to the
text quoted in the README.
"""

from pathlib import Path

# The roast itself. One sentence, 115 characters, aimed squarely at the
# hype: agents are sold as autonomous, yet they still need watching the
# moment they are handed real access.
ENTRY_TEXT = (
    "AI agents are toddlers with API keys: fearless, tireless, "
    "and one unsupervised minute from redecorating production."
)

OUTPUT_FILE = Path("/output/entry.txt")


def emit_entry() -> Path:
    """Create the output directory if missing, then write the entry."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY_TEXT, encoding="utf-8")
    return OUTPUT_FILE


if __name__ == "__main__":
    emit_entry()
