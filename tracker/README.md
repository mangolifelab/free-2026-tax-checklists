# 2026 Tax Checklist Tracker (Google Sheets / Excel)

Ready-to-import tracker for the 20 free 2026 tax checklists — 474 items.

| File | What it is |
|---|---|
| `2026-tax-checklist-tracker.csv` | One flat sheet: 474 rows, one per document item. Import with Google Sheets **File → Import** or Excel **Data → From Text/CSV**. |
| `2026-tax-checklist-tracker.xlsx` | Workbook: **Start here** · **Tracker** (474 rows, filter on row 1, Status dropdown + colour rules) · 20 checklist tabs (Done / Status dropdowns). |

## Columns

| Column | Notes |
|---|---|
| Checklist No | 01–20 |
| Checklist | e.g. 2026 Form 1040 — Individual Tax Return Checklist |
| Due / Cadence | The first date card printed on the checklist (return due, cadence or filing date) |
| Key Date 2 / Limit | The second card printed on the checklist (extension date, threshold, fee, wage base …) |
| Section | e.g. A · Income documents |
| Item ID | A-1, B-2 … — the same numbering as PBC Portal's presets (C-3 stays C-3 year over year) |
| Document / Item | What to request from the client |
| Details | The note printed on the checklist |
| Status | Not started · Requested · Received · Needs review · Accepted · Returned · N/A |
| Client Name, Requested Date, Received Date, Notes | Fill these in for your firm |

Copy one row block per client, or filter by `Checklist No` and paste a client name down the `Client Name` column.

**Privacy:** a filled-in tracker contains client names — keep it private and do not commit it to a public repository.

License: CC BY 4.0 — Mango Life Lab — PBC Portal (<https://pbc.mangolifelab.com/checklists>) · Free client portal: <https://pbc.mangolifelab.com/free-client-portal>
