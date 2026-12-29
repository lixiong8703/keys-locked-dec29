# Keys Locked Themselves Inside — One-Sentence Excuse

![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)
![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/lixiong8703/keys-locked-dec29/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/lixiong8703/keys-locked-dec29/reward.svg)

An entry for the make.fun bounty
[Your Keys Locked Themselves Inside - One-Sentence Excuse](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01):
the keys have locked themselves in, you are stuck at the door, and the
program writes the one sentence of excuse the keys themselves would make.

## What it does

`main.py` takes the sentence from `line.py`, checks its shape (a single
sentence, 1–200 characters, plain ASCII, no stray whitespace), and writes
it to `/output/entry.txt` with no trailing newline. The text is fixed, so
every run produces identical bytes.

## The line

> We didn't lock you out; we just wanted one night off from being stabbed
> blindly at the keyhole while you juggled groceries and a melting ice cream.

## Running it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no input files.
