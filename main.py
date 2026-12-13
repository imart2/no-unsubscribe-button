"""Write one excuse for a 400-line config to /output/entry.txt.

The excuse is scale: hello world is a greeting addressed to eight
billion recipients, and none of them can unsubscribe. A config
that large is just the mailing list behaving responsibly."""

import os

LINE = (
    "I needed a 400-line config to print 'hello world' because th"
    "at's 'hello' with eight billion recipients and no unsubscribe button."
)


def validate(line: str) -> str:
    """Hold the line to the gate and the brief.

    Gate: UTF-8 text of 1 to 300 characters, not only white space.
    Brief: exactly one line; the checks below pin the joke's moving
    parts so a careless edit cannot quietly break the punchline.
    """
    assert 1 <= len(line) <= 300, "entry must be 1-300 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    assert line.startswith("I needed a 400-line config"), "agent owns it"
    assert "'hello world'" in line, "the greeting must be named"
    assert "eight billion recipients" in line, "scale is the twist"
    # The reversal is consent: a hello is friendly until it is mass
    # mail with no opt-out, so the line must end on the missing
    # unsubscribe button rather than on the config itself.
    assert line.endswith("no unsubscribe button."), "the punch lands last"
    return line


def describe(line: str) -> str:
    """Summarise a checked line for a human reading the terminal.

    The summary never reaches the output file. It exists so a person
    running this by hand can see the shape of the line at a glance
    without opening anything.
    """
    words = len(line.split())
    return f"{words} words, {len(line)} characters"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).endswith("129 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
