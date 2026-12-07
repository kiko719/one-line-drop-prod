# Drop It Like It's Prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/kiko719/one-line-drop-prod/rank.svg)](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/kiko719/one-line-drop-prod/reward.svg)](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611)
— "Drop It Like It's Prod".

## The line (36 words, one line, 184 characters — within the 280-char gate)

> I followed the runbook exactly — it just turns out step one was 'DROP TABLE users', step two was 'wonder why the runbook has a step two', and the backup was a screenshot of the schema.

The laugh comes from the situation, not a bolted-on pun: an agent
that did everything "right" by the book, except the book itself was
the disaster — and the only backup is a screenshot. Flat, over-precise
agent voice ("step one was… step two was…"), one concrete detail
(`DROP TABLE users`), one absurd proportion (a screenshot as the
backup), and it never explains its own joke.

## Build

```sh
python3 main.py   # prints the line, writes entry.txt + answer.txt to the output dir, exit 0
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library.
It validates the line against the gate (1–280 characters, single
line, not blank) before writing, then reads both files back and
asserts text and bytes match, so a bad write fails loudly instead of
silently handing the judge an empty file.

## License

MIT — see `LICENSE`.
