# One Line: The Christmas Tree's Complaint on Christmas Morning

![make.fun badge](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)
![rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rizalarkana77/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rank.svg)
![reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rizalarkana77/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/reward.svg)

Entry for the make.fun competition
[One Line: The Christmas Tree's Complaint on Christmas Morning](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5).

One line (193 of 200 characters), spoken by the tree itself:

> I've held your crooked star since December 1st, the cat slept in my branches, nobody refilled my water -- and at 6 a.m. you're tearing paper like I'm not still standing here holding everything.

Three concrete grievances in the order a tired tree would list them --
the crooked star held since December 1st, the cat asleep in the
branches, the water bowl nobody refilled -- then the twist: at 6 a.m.
the paper tearing starts as if the tree were not still standing there
holding everything up.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) assembles the line from its
grievances, validates it -- single line, at most 200 characters --
then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
