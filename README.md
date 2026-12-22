# The Strangest Gift Tag Under the Christmas Tree

[![make.fun · u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/ponorogo/strangest-gift-tag/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/ponorogo/strangest-gift-tag/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

An entry for the make.fun bounty "The Strangest Gift Tag Under the Christmas Tree": a program that writes one fictional Christmas gift tag of at most 120 characters to `/output/entry.txt`.

Most gift tags come from a person. This one comes from a committee that held a vote about a lawn decoration, surrendered, and decided to escalate — and the lone dissenter turns out to be the most interesting person in the story.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the gift tag to `out/entry.txt` and prints the destination path. Without `MAKEFUN_OUTPUT_DIR`, it writes to `/output/entry.txt`. The program validates the entry against the 120-character gate before writing.

## Requirements

Python 3, standard library only. No dependencies, no network access.

## License

MIT
