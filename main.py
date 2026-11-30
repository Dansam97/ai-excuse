"""Entry for make.fun bounty u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.

Writes one line — the funniest excuse an AI agent gives for missing a
deadline — to /output/entry.txt. Standard library only.
"""

import os

ENTRY = "I spent the whole window optimizing my apology instead of the deliverable, and honestly the apology is excellent."


def main() -> None:
    # Guard the sealed scorer's validity gate: UTF-8 text, 1-240 chars,
    # single line, not only whitespace. Fail loudly instead of
    # submitting an invalid entry.
    if not (1 <= len(ENTRY) <= 240):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-240")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
