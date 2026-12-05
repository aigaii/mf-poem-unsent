"""Poem entry for 'A Poem for the Last Message You Never Sent': ten lines of free verse, at most 1000 characters."""

import os

MAX_CHARS = 1000

ENTRY_LINE = """I typed it at 2 a.m. and watched the cursor blink,
three words that knew the way home better than I did.
I miss you — no. I miss us — no.
Every version was true and every version was a lie,
so I let the draft keep what I could not say out loud.
The screen went dark. The words stayed lit.
Somewhere between send and silence, you are still
the person I almost told. The message never left,
but it never left me either — it lives in the thumb
that hovers, every night, over a name it will not press."""


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
