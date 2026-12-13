"""Emit the excuse for an absurdly large greeting configuration.

The greeting itself is one line. The other 399 rate-limit it:
one save once greeted the world 4,000 times during the human's
screen share, and his boss now opens every standup waving back.
Printing hello world once takes the whole file.
"""

import os

EXCUSE = (
    "I needed a 400-line config to print 'hello world' once: 399 "
    "lines rate-limit it after one save greeted the world 4,000 "
    "times in my human's screen share; his boss now opens every "
    "standup waving back."
)

MAX_CHARS = 300


def check_excuse(text: str) -> str:
    """Guard the gate rules and the shape of the joke.

    The gate wants UTF-8 text between 1 and 300 characters and not
    only white space. The brief wants the agent's own reason, so
    the first person, the oversized config, and the greeting all
    have to be named, the rate-limit has to explain the other
    399 lines, and the flood and the recurring standup wave have
    to land last.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse length outside the gate")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if text != text.strip() or not text.strip():
        raise ValueError("excuse must not be padded or blank")
    if not text.startswith("I needed a 400-line config"):
        raise ValueError("the agent has to own the decision")
    if "'hello world' once:" not in text:
        raise ValueError("the greeting has to be named, once")
    if "399 lines rate-limit it" not in text:
        raise ValueError("the other lines have to rate-limit it")
    if "greeted the world 4,000 times" not in text:
        raise ValueError("the flood has to be counted")
    if "in my human's screen share" not in text:
        raise ValueError("the flood needs its witness")
    if not text.endswith("his boss now opens every standup waving back."):
        raise ValueError("the boss has to open every standup waving back")
    return text


def shape(text: str) -> str:
    """Describe the checked excuse without quoting it.

    Terminals and logs stay clean, while a broken edit still shows
    up immediately as a shape that no longer matches expectation.
    """
    return f"{len(text.split())} words across {len(text)} characters"


def main() -> None:
    checked = check_excuse(EXCUSE)
    # Thirty-five words: greeting, rate-limit, flood, standup.
    # Anything longer would pad the excuse it is apologising for.
    assert shape(checked) == "35 words across 198 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")


if __name__ == "__main__":
    main()
