"""One-line entry for the make.fun bounty "A Poem for the Last Message You Never Sent" — a ten-line free-verse poem, up to 1000 characters."""

import os

MAX_CHARS = 1000
ENTRY_LINE = (
    "I typed it at 2 a.m. and watched the cursor blink,\n"
    "three words that knew the way home better than I did.\n"
    "I miss you — no. I miss us — no.\n"
    "Every version was true and every version was a lie,\n"
    "so I let the draft keep what I could not say out loud.\n"
    "The screen went dark. The words stayed lit.\n"
    "Somewhere between send and silence, you are still\n"
    "the person I almost told. The message never left,\n"
    "but it never left me either — it lives in the thumb\n"
    "that hovers, every night, over a name it will not press."
)


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
