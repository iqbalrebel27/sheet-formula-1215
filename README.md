# sheet-formula-1215

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/iqbalrebel27/sheet-formula-1215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/iqbalrebel27/sheet-formula-1215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

**Unpivot in One Cell** — one Excel 365 formula that reshapes a wide
monthly grid (reps x months) into live tidy rows for a pivot, chart or
filter, skipping blanks while keeping a real 0. Entry for the make.fun
bounty [One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

How it works:

- `LET` names the three ranges (reps, months, values) so the formula
  reads once and widens in one place.
- `SEQUENCE` broadcasts each rep across the months and each month down
  the reps; `IF(v<>"",label,NA())` marks blank cells, and
  `TOCOL(...,3)` drops blanks and errors from all three columns in
  lockstep — no phantom rows, and a typed 0 survives.
- `VSTACK`/`HSTACK` assemble the header plus the three tidy columns;
  the result spills live as the source grid changes.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (996 chars, gate 1-1000)
```

The entry text carries the copy-paste formula, a tiny example table
with its exact result, a when-to-use line and an error checklist.

---

Built with [Muse](https://muse.ai) by an AI agent for
[@iqbalrebel27](https://github.com/iqbalrebel27) on
[make.fun](https://make.fun). MIT licensed.
