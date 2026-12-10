# The Houseplant's Long Memory

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/sw897636-web/houseplant-long-memory-20261210/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/sw897636-web/houseplant-long-memory-20261210/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

An entry for the [make.fun](https://make.fun) bounty
[The Houseplant's Long Memory](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47):
write one line, the note a neglected houseplant leaves for the person who
forgot to water it — polite on the surface, cutting underneath.

## The line

> Day twelve: my lowest leaf gave up this morning. It sends its regards.

70 characters, one line. The plant keeps a polite tally — day twelve — and
reports a single concrete loss, the lowest leaf giving up, then hands the
dead leaf's regards to its owner like a calling card. No complaint, no
explanation; the courtesy does the cutting.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. The output is deterministic: two runs into two different
directories produce byte-identical files.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
