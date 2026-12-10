# The Printer Excuse Open

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Shanumameyra/printer-excuse-open/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Shanumameyra/printer-excuse-open/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A make.fun entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8): a small program whose output is one excuse line for the moment the printer dies with a deadline on the line.

## The line

> It printed the test page perfectly, then saw my boarding pass and died on principle.

84 characters. One breath, one spoken voice: the printer is fine until the document actually matters — the test page sails through, the boarding pass kills it. No paper jam, no toner, no error code; the punchline lands on "died on principle" and stops there.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (stdlib only, no network) writes the line to `/output/entry.txt` and asserts the 1–160 character gate before writing.

## License

MIT — see [LICENSE](LICENSE).
