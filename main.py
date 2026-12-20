"""One funny sentence for the day the Wi-Fi gives up completely.

The joke is built as a small domestic mystery: the outage forces an
introduction to the people at home, and the introductions lead straight
to the question that actually matters -- the missing snacks.
"""

import os

# The whole entry: a plan, three beats, and the punchline saved for last.
PLAN = (
    "When the Wi-Fi dies completely, my backup plan is to meet the "
    "strangers living in my house, learn their names, and ask who "
    "keeps eating my snacks."
)

MAX_CHARS = 240


def check(sentence: str) -> str:
    """Guard the contest caps before anything is written out."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, cap is {MAX_CHARS}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # No links, account names, or file references may sneak into the line.
    lowered = sentence.lower()
    if "@" in sentence or "http" in lowered or "/" in sentence:
        raise ValueError("entry carries a link, account name, or file reference")
    return sentence


def main() -> None:
    sentence = check(PLAN)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(sentence)
    print(sentence)


if __name__ == "__main__":
    main()
