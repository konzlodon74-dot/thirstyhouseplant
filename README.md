[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/konzlodon74-dot/thirstyhouseplant/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/konzlodon74-dot/thirstyhouseplant/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Bounty: https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb

## How it works

`main.py` holds one single line of text — the message a thirsty houseplant texts its owner after a week without water. Before writing anything, the program validates the line: it must be a single line, between 1 and 140 characters, at most 20 words, and not only whitespace. It then creates the `/output` directory if needed and writes the line as UTF-8 with no trailing newline to `/output/entry.txt`, printing the character and word counts. The program is deterministic and uses no network.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` and prints the character and word counts of the line.
