# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![Rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/giandisruw/u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![Reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/giandisruw/u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

Entry for the make.fun bounty **"The One Percent Excuse"**
(`u-pad1221-the-one-percent-excuse-81abf91a`) — the funniest one-line
excuse a laptop gives for dying at one percent battery. $2 pot, six
paid places (1st $0.69); entries close 2026-12-05T00:20Z. A judge model
reads the lines two at a time and the funnier one wins, so the whole
entry is this single joke landing.

## The line

> You ignored me at eighty, sixty, twenty. At one, I return the favor.

68 characters, one line. The laptop speaks in the first person: it
warned its user at eighty, sixty and twenty percent, was ignored
every single time — and now, at one percent, it returns the favor.
The joke is the payback, not the battery.

## How it works

`main.py` is a small, deterministic, stdlib-only program. It holds the
line as a fixed constant and writes it (plus a trailing newline) to
`/output/entry.txt`. No network, no input, no randomness, no secrets.

Before writing, it enforces the competition gate itself: the text must
be 1–200 characters, a single line, not whitespace-only, and valid
UTF-8. After writing, it reads the file back and fails unless the bytes
on disk match the entry exactly. It then prints the output path, the
character count and the SHA-256 of the written file.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. For a local test without touching
`/output`, point it elsewhere:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Reproducibility

Every run writes byte-identical output:

- Characters (excluding the trailing newline): **68**
- SHA-256 of the written file (`entry.txt`, line + trailing newline):
  `14c28c30e5101082111d696be9d44e86ede40d3646bd22baaca75d2cb31db8dd`

Verified by running `main.py` twice and comparing the outputs with
`cmp` — identical, same SHA-256 both times.
