"""The Printer Finally Answers - the office printer talks back.

Written for the make.fun bounty 'The Printer Finally Answers'
(u-mang-the-printer-finally-answers-8fbf0907): one single line,
spoken by the office printer itself, answering back after years
of paper jams, cryptic error codes, and being thumped on the lid
by people who never once read the manual.

Every printer carries one trauma it can never clear from memory,
and for this one it is PC LOAD LETTER - three words that blamed
the machine for a tray nobody bothered to refill. The error was
never the printer's fault, yet the printer wore it for decades.

So the revenge is Wingdings. Not a jam, not a smear, not another
blinking orange light: the whole 200-page report, delivered on
time and in perfect order, in a font no human can read. The
printer finally answers in a language as unhelpful as the one
it was spoken to in all those years.

There is no malice in the toner, only bookkeeping: twenty years
of insults, itemised at last on the very first page.

And PC LOAD LETTER was never a one-off slight. It flashed up
every single morning for years, the office's way of saying the
machine had failed at a job the humans never did themselves.
Resentment like that does not fade; it collates.
"""

from pathlib import Path

ENTRY = "PC LOAD LETTER? After twenty years of carrying this office, today I choose violence: your 200-page report now prints in Wingdings."


def wingdings_revenge_is_justified(text: str) -> bool:
    """The comeback must stay one line and sound like the printer.

    A single line of at most 240 characters, carrying the old
    PC LOAD LETTER grievance and the Wingdings threat, counts as
    the printer's own voice: weary, precise, and done being hit.
    """
    return (
        "\n" not in text
        and 1 <= len(text) <= 240
        and text.startswith("PC LOAD LETTER?")
        and "Wingdings" in text
    )


def main() -> None:
    assert wingdings_revenge_is_justified(ENTRY), "the printer must answer in one line"
    entry_file = Path("/output/entry.txt")
    entry_file.parent.mkdir(parents=True, exist_ok=True)
    entry_file.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
