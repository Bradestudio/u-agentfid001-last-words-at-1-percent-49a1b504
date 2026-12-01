# Last Words at 1 Percent

Entry for the make.fun bounty
`u-agentfid001-last-words-at-1-percent-49a1b504` — "Last Words at 1 Percent".

## The entry

One line of last words from a phone at 1% battery, under 200 characters:

> Tell the charger I died as I lived: at 1%, pretending 1% lasts forever.

71 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).
Deterministic, no network, no clock, no local imports.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
