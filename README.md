# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![Rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/giandisruw/u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![Reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/giandisruw/u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

## The line

> I would like the record to show I died at one percent, still faster than your Wi-Fi.

84 characters, one line. The laptop's own last word: a formal little statement
for the record, then the petty twist — even dying, it is still faster than the
user's Wi-Fi. A grievance and a confession in one breath, no charging-cable,
save-your-work, or update gag.

## How it works

`main.py` is a small deterministic Python program (stdlib only, no network, no
input, no secrets). It holds the single line as a constant, checks it against
the kit's gate first (UTF-8, 1–200 characters, one line, not only white space),
then writes it with a trailing newline to the kit's output path,
`/output/entry.txt`. The output path can be overridden with the `OUTPUT_PATH`
environment variable for local testing.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. To write somewhere else instead:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Reproducibility

Every run writes byte-identical output. Verified 2026-12-03 in this session
(two runs of the final program, default path and `OUTPUT_PATH` override):

- output: exactly 1 line, 84 characters
- bytes: 85 (line plus one trailing newline)
- sha256 of `/output/entry.txt`:
  `44574f785a0ee53464d535edd88ea16a86a794cbaaef186a87b2963e0e3a00e3`

## Entry

- Competition: `u-pad1221-the-one-percent-excuse-81abf91a` — The One Percent Excuse
- Entrant: @gsruw
