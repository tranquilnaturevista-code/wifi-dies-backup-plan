#!/usr/bin/env python3
"""Write the one-sentence backup plan for when the Wi-Fi dies.

Entry for the make.fun bounty "Wi-Fi Dies, One Sentence: The Funny
Backup Plan". Deterministic: no network, no randomness, no clock
reads. Writes one UTF-8 sentence (136 characters) to
/output/entry.txt. The plan treats alphabet soup as an emergency
search engine, with the noodles blamed for buffering in Italian.
"""

from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I will interrogate alphabet soup until it "
    "spells an answer and blame the floating noodles for buffering "
    "in Italian."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-240 UTF-8 characters,
    # not only whitespace. Fail loudly here rather than silently
    # writing an entry the gate would refuse. The brief also asks
    # for exactly one sentence, so the only full stop is the last
    # character.
    assert 1 <= len(ENTRY) <= 240
    assert "\n" not in ENTRY and ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    text = ENTRY + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        # Local fallback for machines where /output is not writable;
        # in the scorer sandbox /output is the writable output dir,
        # so this branch never changes scorer behaviour.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
