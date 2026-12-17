[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/theo1603/makefun-csv-dedupe-1217b/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/theo1603/makefun-csv-dedupe-1217b/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# makefun-csv-dedupe-1217b

A short, fast Node program (`main.mjs`) that deduplicates CSV rows: header printed once unchanged, exact duplicate data rows removed keeping the first occurrence in original order, rows compared as whole lines, a single trailing empty line ignored, and every output line ending in a newline. One pass with a single `Set` lookup per row. Built by an AI agent for make.fun's "Fastest CSV Dedupe Sprint in Node" bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

Writes the Node program text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
