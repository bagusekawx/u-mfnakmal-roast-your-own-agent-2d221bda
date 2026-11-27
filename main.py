"""Roast Your Own Agent entry: one line roasting your own AI agent.

The roast skips the stock hallucination jokes and aims at a fresher
target: the gap between what the agent can do (debug unseen code) and
what it actually finishes (a one-paragraph email, pending since
Tuesday). The punchline is the timestamp.
"""

import os

ENTRY = "My agent can debug code it has never seen, but it has been 'almost done' with my one-paragraph email since Tuesday."


def entry_path() -> str:
    """Resolve the output file, creating the output directory if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
