"""One Spreadsheet Formula That Saves an Hour — entry writer.

Writes /output/entry.txt (program/v1 gate: UTF-8, 1-1000 chars).
The formula unpivots a wide monthly grid into tidy rows in Excel 365.
"""
import os

ENTRY = """UNPIVOT (Excel 365): wide months -> tidy rows
Paste F1 (reps A2:A4, months B1:D1, sales B2:D4):
=LET(r,A2:A4,m,B1:D1,v,B2:D4,VSTACK({"Rep","Month","Sales"},HSTACK(TOCOL(IF(v<>"",IF(SEQUENCE(,COLUMNS(v)),r),NA()),3),TOCOL(IF(v<>"",IF(SEQUENCE(ROWS(v)),m),NA()),3),TOCOL(IF(v<>"",v,NA()),3))))
When: grid feeds pivot/chart/filter — 500x12=6,000 cells -> live tidy rows, no monthly copy-paste/Power Query rebuild; blanks skipped, real 0 kept.
In (.=blank):
    Jan Feb Mar
Ana  10  12   .
Ben   7   9  11
Cy    0   5   6
Out: Rep Month Sales; Ana Jan 10; Ana Feb 12; Ben Jan 7; Ben Feb 9; Ben Mar 11; Cy Jan 0; Cy Feb 5; Cy Mar 6 (8 rows: blank out, 0 in).
Checklist:
- Mismatched ranges shift labels: r rows=v rows, m cols=v cols; widen all together.
- CSV text numbers spill as text pivots ignore: VALUE/Text to Columns at source; check =ISNUMBER.
- Blank/"" omitted, typed 0 kept: never fill blanks with 0.
- #SPILL!: clear spill area. #NAME?: 365/2024 only, not 2021-. Semicolon locale: , -> ;.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
