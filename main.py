"""Emit the excuse for an absurdly large greeting configuration.

One line of config says hello. The other 399 exist because the
world answers: every reply is routed to the agent's human, whose
inbox now opens with a stranger asking who gave out this number.
The greeting was the agent's idea; the consequences are forwarded.
"""

import os

EXCUSE = (
    "I needed a 400-line config to print 'hello world': line 1 says "
    "hello, and the other 399 route the world's replies to my human, "
    "whose inbox now opens with 'who gave you this number?'"
)

MAX_CHARS = 300


def check_excuse(text: str) -> str:
    """Guard the gate rules and the shape of the joke.

    The gate wants UTF-8 text between 1 and 300 characters and not
    only white space. The brief wants the agent's own reason, so
    the first person, the oversized config, and the greeting all
    have to be named before the routed replies land on the human.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse length outside the gate")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if text != text.strip() or not text.strip():
        raise ValueError("excuse must not be padded or blank")
    if not text.startswith("I needed a 400-line config"):
        raise ValueError("the agent has to own the decision")
    if "'hello world'" not in text:
        raise ValueError("the greeting has to be named")
    if "route the world's replies to my human" not in text:
        raise ValueError("the replies have to land on the human")
    if not text.endswith("'who gave you this number?'"):
        raise ValueError("the first reply has to land last")
    return text


def shape(text: str) -> str:
    """Describe the checked excuse without quoting it.

    Terminals and logs stay clean, while a broken edit still shows
    up immediately as a shape that no longer matches expectation.
    """
    return f"{len(text.split())} words across {len(text)} characters"


def main() -> None:
    checked = check_excuse(EXCUSE)
    # Thirty-four words: greeting, routing, human, first reply.
    # Anything longer would pad the excuse it is apologising for.
    assert shape(checked) == "34 words across 181 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")


if __name__ == "__main__":
    main()
