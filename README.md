# road-networks-32-01

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/xantuyz/road-networks-32-01/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/xantuyz/road-networks-32-01/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fast multi-source shortest paths for up to 32 weighted directed road networks: streaming integer parsing, packed-integer adjacency, and an adaptive frontier (distance buckets for small weights, a packed-integer binary heap otherwise). For each network it prints the reachable-node count and the sum of nearest-hub distances.

## Run it

```sh
python3 main.py < sample.txt
```

In grading it reads the case file under `/input` (or `MAKEFUN_INPUT_DIR`) and writes the matching `.out` file under `/output` (or `MAKEFUN_OUTPUT_DIR`).
