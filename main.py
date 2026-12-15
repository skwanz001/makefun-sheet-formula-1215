"""The 9PM Reconciliation Cell — one Google Sheets formula entry.

Angle picked over the generic unpaid-invoice FILTER and the QUERY pivot:
month-end reconciliation is the chore people actually lose an hour to,
eyeballing a bank export against the ledger line by line. One cell lists
every bank line whose reference never made it into the ledger, biggest
amount first, so the leaks surface in the order worth chasing.

The formula, exactly as written in the entry:

    =SORT(FILTER(A2:C,(A2:A<>"")*(COUNTIF(E2:E,C2:C)=0)),2,FALSE)

FILTER keeps bank rows (A2:C) whose ref in column C occurs zero times in
the ledger refs (E2:E); COUNTIF with an array criterion returns one count
per bank row in Google Sheets, and the A2:A<>"" guard drops the blank
rows below the data that the open-ended ranges would otherwise include.
SORT then orders the survivors by column 2 (amount), descending.

Verified before writing: the per-row COUNTIF logic was run in LibreOffice
Calc on the example table (counts 1,1,0,1,0), and the full
filter-then-sort semantics were simulated in Python, returning exactly
the two result rows the entry shows, in that order.
"""

import os

ENTRY = """THE 9PM RECONCILIATION CELL (Google Sheets)
In G2:
=SORT(FILTER(A2:C,(A2:A<>"")*(COUNTIF(E2:E,C2:C)=0)),2,FALSE)

Bank A2:C                 Ledger refs E2:E
Supplier invoice|1240|R101   R101
Rent|900|R102                R102
Bank fee|15|R103             R104
Software|59|R104
Card charge|42.10|R105
Spills from G2:
Card charge|42.10|R105
Bank fee|15|R103

Use when: month-end. Bank export in A:C, booked refs in E; every bank line never entered in the ledger appears, biggest first - no eyeballing two lists line by line for an hour.

Error checklist:
- Blank ref: COUNTIF counts blank cells in E too, so that row vanishes. Fill every ref.
- Duplicate ref: COUNTIF checks existence only, so a second charge reusing a booked ref hides. Refs must be unique.
- "0103" vs 103: COUNTIF treats them as equal. Keep refs in one format.
- Amount as text sorts wrong: reformat B as numbers. #REF! = clear cells right of and below G2.
- #N/A is good news: nothing unmatched."""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8, 1-1000 characters.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
