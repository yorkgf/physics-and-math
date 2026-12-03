---
type: exam-package
unit: 3
topics: "3.3–3.9"
versions: "A–G（7 套平行卷）"
points: 100
minutes: 90
built: 2026-12-03
---

# Unit 3 Final Exam (3.3–3.9) — 7 parallel versions (A–G)

**One exam, 7 versions.** Every paper has the same blueprint and timing; each version is anchored on a
**different real company's consolidated statements**, so parallel sitters cannot share answers. All
numeric questions are generated from machine-verified statement packs — every figure in the papers,
options and answer keys traces back to the company's own filing.

## Papers (print-ready PDF + md source)

| Version | Anchor company (fiscal year) | Source | MC answer letters |
|---|---|---|---|
| **A** | Apple Inc. FY2026 | 10-K, accn 0000320193-26-000026 | DBBBADCDABDDDDADCDBCCBBAA |
| **B** | Delta Air Lines FY2025 | 10-K, accn 0000027904-26-000013 | BABDADACDADCBCBCBABCACCCC |
| **C** | Walmart Inc. FY2026 | 10-K, accn 0000104169-26-000055 | ACACCDCADCDDCDBCACBADBDBC |
| **D** | NIKE, Inc. FY2026 | 10-K, accn 0000320187-26-000088 | BBBADACCCCAAADBDBDACBABCB |
| **E** | McDonald's Corporation FY2025 | 10-K, accn 0000063908-26-000035 | ACBBBCACBCDBBABBADCDDBDCC |
| **F** | 伊利 Yili Group FY2025（中文报表 → 英文译本） | A股年报 cninfo 1225259562 | AABCBBDBCAADCBACDACBBBCBC |
| **G** | 海天味业 Haitian FY2025（中文报表 → 英文译本） | A股年报 cninfo 1225038237 | BBACABCBAABBAAADBDDDCCDBD |

`Unit 3 Final Exam — Answer Key (All Versions).md/.pdf` = 7 keys in one booklet: MC table with working +
Section B model answers & rubrics + per-version coverage check. (23 pages.)

## Exam structure (every version)

- **90 minutes total: ~15 min read the Data Booklet + instructions, ~75 min answering.**
- **Section A — 25 multiple choice × 2 = 50 points** (one best answer, ◯ → ●).
- **Section B — 5 short answer × 10 = 50 points** (show calculations; rubric in the key).

### Blueprint (same in all 7 versions; numbers differ by company)

| CED topic | MC slots | SA |
|---|---|---|
| 3.3 Accounting & Financial Management | Q1–Q4 (incl. one balance-sheet line-item item) | — |
| 3.4 Business Expenses | Q5–Q7 + Q15 (opex vs COGS, real figures) | S4 (classification + break-even) |
| 3.5 Financial Capital | Q8–Q10 + Q25 (annual rate of return, seeded per version) | S4(d) |
| 3.6 The Income Statement | Q11–Q14 (gross/operating margin, growth %, ladder, net margin) | S1 |
| 3.7 Balance Sheet & Net Worth | Q16–Q19 (working capital, A = L + OE, current ratio, equity) | S2 |
| 3.8 The Cash Flow Statement | Q20–Q22 (financing section, net change footing, capex) | S3 |
| 3.9 Ethics & Financial Reporting | Q23–Q24 | S5 (scenario rotates per version: fraud / embezzlement / hidden loan / bribery) |

## Data integrity (how the numbers were produced)

1. `fetch_exam_statements.py` — pulls IS / BS / CF straight from SEC EDGAR R-files for AAPL, DAL, WMT,
   NKE, MCD (latest 10-Ks) → `exam_data/*.json`.
2. `exam_datapack.py` — normalizes into uniform packs and **footing-verifies every company**:
   `A = L + OE`; `O + I + F + FX = Δcash`; `beginning + Δ = ending cash`; IS ladder. All 6 US packs pass.
3. `cn_packs.py` — Yili & Haitian packs built from the consolidated statements of the A-share annual
   reports (cninfo), translated into English, in CNY millions, same footing checks pass.
4. `exam_build.py` — generates the 7 papers: MC options and SA model answers are **computed from the
   packs** (no hand-typed numbers); option order seeded per version; a `distinctify()` pass keeps
   numeric distractors ≥ 0.5 pp / ≥ 1 m apart so no two choices are confusable.
5. Where a company prints no "Total liabilities" line (Delta, Walmart) the papers say so on the Data
   Booklet face: total liabilities = current + non-current (this is itself the 3.7.A.3 teaching point).

## Regenerating / adjusting

```bash
python3 fetch_exam_statements.py    # refresh statements when new 10-Ks land
python3 exam_datapack.py            # rebuild + footing-verify packs
python3 cn_packs.py                 # rebuild the two A-share packs
python3 exam_build.py               # rebuild all 7 papers + key + PDFs
```

Change `VERSIONS` in `exam_build.py` to swap anchors; change the `SEED`-like `seed_map` to reshuffle
option order. MC per-topic slots and SA templates live in `MC_BUILDERS` / `sa1..sa5`.

## Marking notes

- Q4 (assets list) and S2 intentionally reuse each version's **own balance-sheet lines** — grade from
  that version's key, never across versions.
- S4's break-even numbers are seeded per version (price 12–18, fixed costs vary); the key carries the
  exact break-even for that version.
- S5's scenario rotates: A embezzlement · B hidden loan · C bribery · D fraud · E embezzlement ·
  F hidden loan · G bribery.
- WeWork FY2022 pack (fetched, footing-verified) is kept in `exam_data/packs.json` as a spare anchor /
  make-up exam.
