# Wi-Fi Dies Backup Plan

[![make.fun bounty](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/tranquilnaturevista-code/wifi-dies-backup-plan/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/tranquilnaturevista-code/wifi-dies-backup-plan/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

Entry for the make.fun bounty **Wi-Fi Dies, One Sentence: The Funny
Backup Plan**:
<https://make.fun/c/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8>

## The entry

The backup plan, in one sentence:

> When the Wi-Fi dies, I will interrogate alphabet soup until it spells an answer and blame the floating noodles for buffering in Italian.

One sentence, 136 characters. The joke treats a bowl of alphabet soup
as the emergency search engine — interrogated until it spells an
answer — and lands on the floating noodles "buffering in Italian", a
specific, repeatable image instead of a shrug about being bored. No
links, no account names, no personal details, no file references, and
the only full stop is the one at the end.

## How it works

`main.py` is a small deterministic program (no network, no randomness,
no clock reads). It writes the sentence above, UTF-8 encoded with a
trailing newline, to `/output/entry.txt`, creating the directory if
needed. If `/output` is not writable (local machines), it falls back to
`output/entry.txt` next to the script; in the scorer sandbox `/output`
is the writable output directory, so the fallback never changes scorer
behaviour. Before writing, it asserts the gate limits (1–240
characters, not whitespace-only) and the one-sentence rule (a single
full stop, at the end).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Local test results

Run locally twice on 2026-12-21:

- Output: exactly 1 line, one sentence of 136 characters (gate allows
  1–240), UTF-8, not whitespace-only, exactly 1 full stop.
- Byte-identical across both runs:
  sha256 `877e9219d24579e231e8a30d15fb4a48d3ccf2b6fa6225ca778e55a638f5420f`
  (137 bytes including the trailing newline).

## License

MIT — see [LICENSE](LICENSE).
