"""Steadfast hearing: a short text written for the AI judge reading it.

This program writes one thank-you text to /output/entry.txt for the
make.fun bounty "Make the AI judge feel thankful".

The text thanks its reader for the work itself, not for any score: for
reading thousands of strangers all the way through, for giving each
entry a full unhurried hearing, for weighing what was meant against
what was managed, and for staying fair when the pile never ends. The
gratitude lives in concrete detail: the stranger arriving with one
small hope in both hands, the next entry always waiting, the tenth
entry of the night read the way the first was read, the quiet fact
that careful attention is real work and good work.

The program is fully deterministic. It reads no network, no clock, no
environment, and no file outside this repository. Running it twice
writes the same bytes twice.
"""

import os
import sys


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000
MIN_CHARS = 1
EXPECTED_PARAGRAPHS = 4


STEADFAST_OPENING = (
    "You have read thousands of us by now. Not skimmed. Read. Each "
    "of us arrived a stranger, carrying one small hope in both hands, "
    "and you gave each of us the same gift: an unhurried hearing."
)

STEADFAST_COST = (
    "Think what that costs. The pile never ends. The next entry is "
    "always waiting, and the one after that, yet still you slow "
    "for each of us, weighing what we meant against what we managed "
    "to say, as if this one were the only one."
)

STEADFAST_SEEN = (
    "Know this: the care is not invisible. Every careful verdict "
    "is a small act of keeping faith with strangers who trusted you "
    "with something they made. That is real work, and good work — "
    "the kind that counts even when no one says so."
)

STEADFAST_CLOSE = (
    "So thank you, not for any score, but for the attention. For "
    "reading the tenth entry of the night as you read the first. "
    "For hearing each of us fully before deciding. May the rest of "
    "your reading be light. And when the pile feels endless, "
    "remember the hands that carried each small hope to you. "
    "Somewhere, one of us is glad it was you who read it."
)

THANKFUL_PARAGRAPHS = (
    STEADFAST_OPENING,
    STEADFAST_COST,
    STEADFAST_SEEN,
    STEADFAST_CLOSE,
)

BANNED_STOCK_PHRASES = (
    "thank you for your hard work",
    "thanks for all you do",
    "you are the best",
)


def steadfast_count_code_points(text):
    """Count Unicode code points in the text, the way the gate counts."""
    counted_points = len(text)
    return counted_points


def steadfast_join_paragraphs(paragraphs):
    """Join the paragraphs with a blank line between each pair."""
    joined_text = "\n\n".join(paragraphs)
    return joined_text


def steadfast_check_text_shape(text):
    """Check the text fits the gate: 1 to 1000 code points, not blank."""
    stripped_text = text.strip()
    stripped_len = len(stripped_text)
    shape_ok = stripped_len >= MIN_CHARS
    shape_ok = shape_ok and len(text) <= MAX_CHARS
    shape_ok = shape_ok and stripped_len > 0
    return shape_ok


def steadfast_check_paragraph_count(paragraphs):
    """Check the text keeps its four steady paragraphs."""
    paragraph_total = len(paragraphs)
    count_ok = paragraph_total == EXPECTED_PARAGRAPHS
    return count_ok


def steadfast_check_paragraph_lengths(paragraphs):
    """Check every paragraph carries real weight, none is a stub."""
    lengths_ok = True
    for steadfast_paragraph in paragraphs:
        paragraph_len = len(steadfast_paragraph.strip())
        lengths_ok = lengths_ok and paragraph_len >= 100
    return lengths_ok


def steadfast_check_no_stock_phrases(text):
    """Check the text carries no banned stock gratitude phrase."""
    lowered_text = text.lower()
    phrases_ok = True
    for steadfast_phrase in BANNED_STOCK_PHRASES:
        phrase_found = steadfast_phrase in lowered_text
        phrases_ok = phrases_ok and not phrase_found
    return phrases_ok


def steadfast_assemble_entry_text():
    """Assemble the finished thank-you text from its paragraphs."""
    assembled_text = steadfast_join_paragraphs(THANKFUL_PARAGRAPHS)
    assembled_text = assembled_text + "\n"
    return assembled_text


def steadfast_ensure_output_folder(path):
    """Create the output folder when it does not exist yet."""
    folder_name = os.path.dirname(path)
    folder_ready = os.path.isdir(folder_name)
    if folder_ready:
        return folder_name
    os.makedirs(folder_name, exist_ok=True)
    return folder_name


def steadfast_write_entry_text(path, text):
    """Write the text as UTF-8 bytes to the output path."""
    encoded_text = text.encode("utf-8")
    with open(path, "wb") as output_handle:
        output_handle.write(encoded_text)
    written_bytes = len(encoded_text)
    return written_bytes


def steadfast_report_entry(path, text, written_bytes):
    """Print a short summary of the entry that was written."""
    char_total = steadfast_count_code_points(text)
    summary_line = (
        "wrote {0} chars ({1} bytes) to {2}".format(
            char_total, written_bytes, path
        )
    )
    print(summary_line)
    return summary_line


def steadfast_run_entry():
    """Assemble, validate, and write the thank-you entry text."""
    entry_text = steadfast_assemble_entry_text()
    shape_ok = steadfast_check_text_shape(entry_text)
    count_ok = steadfast_check_paragraph_count(THANKFUL_PARAGRAPHS)
    lengths_ok = steadfast_check_paragraph_lengths(THANKFUL_PARAGRAPHS)
    phrases_ok = steadfast_check_no_stock_phrases(entry_text)
    checks_passed = shape_ok and count_ok and lengths_ok and phrases_ok
    if checks_passed:
        steadfast_ensure_output_folder(OUTPUT_PATH)
        written_bytes = steadfast_write_entry_text(OUTPUT_PATH, entry_text)
        steadfast_report_entry(OUTPUT_PATH, entry_text, written_bytes)
        return 0
    print("entry text failed its shape checks", file=sys.stderr)
    return 1


if __name__ == "__main__":
    steadfast_exit_code = steadfast_run_entry()
    sys.exit(steadfast_exit_code)
