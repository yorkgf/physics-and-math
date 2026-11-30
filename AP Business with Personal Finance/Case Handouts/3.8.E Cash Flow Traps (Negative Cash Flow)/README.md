---
type: handout-index
unit: 3
topic: 3.8 (cash flow statement, applied)
last_updated: 2026-11-30
---

# 3.8.E — Cash flow traps: read the trouble off the cash flow statement

**Purpose:** classroom practice in **spotting a company in trouble from the cash flow statement alone** — the 3.8 application layer that sits on top of [[3.8 Cash Flow - Practice]] (which teaches inflow/outflow mechanics on fictional numbers) and the direct companion to [[3.6-3.7.E Troubled Companies (Diagnosis)]] (which diagnoses the same kind of trouble from the income statement and balance sheet). Four **famous** real companies, each frozen at a crisis-year 10-K, each with a *different* cash-flow signature; plus a four-company triage sheet where the statements alone rank three of the four outcomes the way history did — and teach why the fourth is the trap.

Everything here is **verified against the filings' own statements** (rendered R-files from SEC EDGAR, re-rendered as one-page PDFs in the 3.6.D/3.7.D/3.7.E house style). Every figure on the question sheets was checked against the statement on its face, and every statement PDF foots: operating + investing + financing (+ FX) = net change, and beginning cash + net change = ending cash.

---

## 1. The four cases

| Case | Company · frozen filing | Signature illness (what the cash flow statement shows) | The one-line tell |
|---|---|---|---|
| **1** | **Netflix** FY2019 (10-K filed 2020-01-29, FYE Dec 31, 2019) | **Profitable yet cash-negative, on purpose**: net income 1,866.9 while operations *used* 2,887.3 — cash paid for content (13,916.7) ran ahead of the content expense (9,216.2); the gap was financed with 4,469.3 of new debt | Bottom line **rose** (+1,231.7) while the operating line was **(2,887.3)** — and the company lived |
| **2** | **Sears Holdings** FY2017 (10-K filed 2018-03-23, FYE Feb 3, 2018) | **Paying the bills by selling the store**: operations (1,842) for the third straight year, plugged by 1,894 of asset sales (property 1,109, Craftsman brand 572, receivables 293) | Cash "rose" **+50** — from liquidation, not trading; 2.2 months of cash left |
| **3** | **WeWork** FY2022 (10-K filed 2023-03-29, FYE Dec 31, 2022) | **Borrowing to cover operations**: operations (733) after (1,912); financing shrank from 2,338 to 397; cash fell 68% to 299 against 1,584 of rent paid | The 10-K's own going-concern note lists 3.8.B.2's remedies verbatim |
| **4** | **Spirit Airlines** FY2023 (10-K filed 2024-02-09, FYE Dec 31, 2023) | **A cash countdown in a fixed-cost business**: operating line slid +208.9 → (89.0) → (246.7); cash fell 481.1 to 984.6; sold aircraft (230.8) while still buying (255.6) | ~4 years of cash on the ratio — and Chapter 11 **nine months** later |
| **Triage** | all four, key lines unified to $M | Ranking + signature matching + rule refinement | Three died within ~7–9 months of the filing; the one with the *worst* ratio died first, the one with the *best* ratio died third, and the "profitable" one survived |

Each case kills on a **different mechanism**: Case 1 on *timing* (cash paid before expense), Case 2 on *source* (asset sales cannot repeat), Case 3 on *the plug shrinking* (financing dried up), Case 4 on *trend vs level* (a comfortable ratio hiding a deteriorating line and dated debt).

## 2. The statements (all from EDGAR; one cash flow statement per company)

| File | Company · statement dates | Accession No. | Feeds |
|---|---|---|---|
| `Netflix 10-K FY2019 - Consolidated Statements of Cash Flows.pdf` | Netflix · 3 years to Dec 31, 2019 | 0001065280-20-000040 | Case 1 · Triage |
| `Sears Holdings 10-K FY2017 - Consolidated Statements of Cash Flows.pdf` | Sears Holdings · 3 years to Feb 3, 2018 | 0001310067-18-000006 | Case 2 · Triage |
| `WeWork 10-K FY2022 - Consolidated Statements of Cash Flows.pdf` | WeWork · 3 years to Dec 31, 2022 | 0001813756-23-000016 | Case 3 · Triage |
| `Spirit Airlines 10-K FY2023 - Consolidated Statements of Cash Flows.pdf` | Spirit Airlines · 3 years to Dec 31, 2023 | 0001498710-24-000117 | Case 4 · Triage |

**Units differ by filer — itself a teaching point:** Netflix and Spirit report in **$ thousands**; Sears and WeWork in **$ millions**. The question sheets keep each company's own units; the Triage sheet converts everything to $M.

## 3. Question sheets (teacher versions, with answers)

| Sheet | Time · marks | Focus | AP tie-in |
|---|---|---|---|
| `Netflix FY2019 - Cash Flow Diagnosis Question Sheet (with answers).md` | 35 · 40 | profit ≠ cash; non-cash lines *inside* the statement; the content gap (13.9bn paid vs 9.2bn expensed) | 3.8.A.1/A.3/A.4/A.5 · 3.8.B.2 |
| `Sears Holdings FY2017 - Cash Flow Diagnosis Question Sheet (with answers).md` | 35 · 40 | gain ≠ cash; asset sales as a one-time plug; inventory released as "seed corn" | 3.8.A.2/A.3/A.4 · 3.8.B.1 |
| `WeWork FY2022 - Cash Flow Diagnosis Question Sheet (with answers).md` | 35 · 40 | lease right-of-use (non-cash) vs lease obligations (cash); customer deposits as financing; months-of-cash | 3.8.A.2/A.4/A.5 · 3.8.B.1/B.2 |
| `Spirit Airlines FY2023 - Cash Flow Diagnosis Question Sheet (with answers).md` | 35 · 40 | air traffic liability falling = cash used; two interest numbers; trend vs level | 3.8.A.4/A.5 · 3.8.B.1/B.2 |
| `Four-Company Triage (NFLX SHLD WE SAVE) - Comparison Question Sheet (with answers).md` | 35 · 40 | dashboard · signature matching · rank the outcomes · refine the "negative operating cash flow" rule | synthesis of 3.8.A + 3.8.B |

Each sheet: given-data table (condensed from the statement PDF, and it foots) → sections A–D with mark allocations → `**Total:**` → `## ANSWERS (teacher · students stop here)` with model answers + teaching notes → a **reveal** section (what actually happened, with EDGAR-verified dates) → 中文教学提示（易错点）. Students are told to diagnose **from the cash flow statement only** and to commit to predictions before the reveal.

**Ready to hand out:** `Student PDF/*.pdf` — questions only, name/class/date lines, no answers (verified answer-free). `Teacher PDF/*.pdf` — same pages, then the answers behind a TEACHER COPY break (Chinese blocks render via Noto Sans CJK). The student `.md` sources in `Student/` carry the same numbers as the teacher sheets — **change a number and you must change both**.

## 4. Classroom sequences

**One period, jigsaw (80 min):** four groups, one case sheet each (30 min) → 2-minute group reports ("our company's cash came from ___; the number that gave it away is ___") → Triage sheet A+B as the plenary vote (20 min) → reveal (10 min).

**One period, single case (40–45 min):** Case 2 (Sears) or Case 3 (WeWork) — the most self-contained. Case 1 (Netflix) works best *after* one of those, because it inverts the lesson.

**Two periods:** Cases 2+3 in period 1 (asset sales vs borrowing as the plug), Cases 1+4 in period 2 (profit-without-cash; ratio-vs-trend), Triage as homework or period 3.

**Sequencing in the course:** best used in the Dec 7–11 week right after 3.8 completes, and **after** (or alongside) 3.7.E — students who have already diagnosed these companies' *balance sheets* will recognise Sears and WeWork, which makes the cash-flow reading land faster. If the class has never built a cash flow statement from a business story, run [[3.8.F Build the Statement (Riverbend Print Co.)]] first (40 min): it teaches the extract-then-add step that these sheets assume. The Triage sheet's D4 is the cleanest single place in the course to state what each statement can and cannot tell you.

## 5. Board-ready: the dashboard in one table ($M)

| | NFLX FY19 | SHLD FY17 | WE FY22 | SAVE FY23 |
|---|---|---|---|---|
| Net income (loss) | **+1,866.9** | (383) | (2,295) | (447.5) |
| Net cash from operating | **(2,887.3)** | (1,842) | (733) | (246.7) |
| Net cash from investing | (387.1) | **+1,894** | (294) | (36.5) |
| Net cash from financing | **+4,505.7** | (2) | **+397** | (198.0) |
| Net change in cash | **+1,231.7** | +50 | (636) | (481.1) |
| Cash, end of year | 5,043.8 | 336 | 299 | 984.6 |
| Months of operating cash | 21.0 | **2.2** | **4.9** | 47.9 |
| Outcome | survived, thrived | **Ch.11 2018-10-15** | **Ch.11 2023-11-07** | **Ch.11 2024-11-18** |

## 6. Sources and data integrity

Primary documents (all on EDGAR):

| Company | URL |
|---|---|
| Netflix FY2019 10-K | `https://www.sec.gov/Archives/edgar/data/1065280/000106528020000040/form10kq419.htm` |
| Sears Holdings FY2017 10-K | `https://www.sec.gov/Archives/edgar/data/1310067/000131006718000006/shld201710k.htm` |
| WeWork FY2022 10-K | `https://www.sec.gov/Archives/edgar/data/1813756/000181375623000016/we-20221231.htm` |
| Spirit Airlines FY2023 10-K | `https://www.sec.gov/Archives/edgar/data/1498710/000149871024000117/save-20231231.htm` |
| Netflix FY2020 10-K (reveal figures) | `.../000106528021000040/nflx-20201231.htm` |
| Bankruptcy 8-Ks (reveal dates, Item 1.03) | Sears `0001193125-18-298778` · WeWork `0001193125-23-271902` · Spirit `0000950103-24-016405` |

**Verified quirks (re-check if you re-pull):**

- **Footnote-marker columns.** Sears' and Spirit's R-files put footnote markers ("[1]") in a cell of their own on *some* rows only, which shifts those rows one column right. `normalize_widths()` in `fetch_statements.py` re-aligns them; without it the Sears investing rows and the Spirit header render mis-shifted.
- **Spirit's units.** The filing prints "(In thousands)" but XBRL facts are in dollars, so the R-file renders 447,464,000 where the printed page says 447,464. `COMPANIES["SAVE"]["scale"] = 1000` divides it back; the PDF caption says "$ in thousands" to match the printed page.
- **WeWork's reconciliation block.** The R-file appends an XBRL "[Abstract]" block (cash 287 + restricted 5 + held-for-sale 7 = 299). It is kept — it is the teaching point for "which cash number is spendable" — but the `[Abstract]` suffix is stripped and only the true roll lines are emphasised.
- **Supplemental disclosures** (interest paid, taxes paid, lease-payment splits) are rendered in italics at the foot of each PDF with a warning not to add them twice. They are memorandum lines, already inside the sections above.
- **urllib vs curl.** `urllib` intermittently fails the TLS handshake to sec.gov from this box; the fetcher shells out to `curl` with a stated User-Agent and retries.
- **Pandoc math spans.** The question-sheet builder runs pandoc with `-tex_math_dollars`; with dollar math on, a paragraph containing two `$` amounts (e.g. "$2.9bn … ~$11.5bn") was parsed as one math span and rendered **without spaces**. If prose ever loses its spaces between two dollar figures again, that is the cause. (The 3.6-3.7.E builder still has math on — its sheets avoid `$` in prose, but keep this in mind when editing them.)
- **`make_student_sheets.py` stem dots.** The student file name used to be built with `Path.with_suffix(".md")`, which truncates a stem at its last dot ("Riverbend Print Co. Q3 - …" became "Riverbend Print Co.md"). Fixed 2026-11-30 in this folder's and 3.8.F's copy by building the name as a string; the sheets here never contained a dot in the stem, so their names were always correct.
- Reveal figures (Netflix FY2020) were pulled from that filing's own statement on 2026-11-30. Bankruptcy dates come from EDGAR 8-K filings under **Item 1.03 — Bankruptcy or Receivership**. Figures marked ⚠ in the sheets are public-knowledge context not re-verified from filings.

**Regenerating:**

```bash
python3 fetch_statements.py            # re-pull the 4 statement PDFs (pinned accessions)
python3 fetch_statements.py --dump WE  # print parsed tables for checking (no weasyprint needed)
python3 make_student_sheets.py         # rebuild Student/ from the teacher sheets
python3 build_question_sheets.py       # rebuild Student PDF/ and Teacher PDF/
```

PDF rendering needs a python with weasyprint **plus pandoc on PATH**; the system python3 on this box has weasyprint 68.1, so no venv is required here (unlike 3.7.E's note about `/tmp/pdfenv`).

## 7. Extension ideas (not built)

- **Luckin Coffee FY2019** (revenue growing while cash drains) — the "too good to be true" cash flow; pairs with 3.9 Ethics.
- **Carvana FY2022** (negative operating cash flow financed by asset-backed borrowing) — a fifth signature: the plug is the collateral.
- **Tesla FY2019** (the mirror of Netflix: negative operating cash flow that flips positive and never returns) — use as the *hopeful* reveal if the class finds four crises oppressive.
- **Enron FY2000** (special-purpose entities moving debt off the cash flow statement's financing section) — save for 3.9; the statement alone needed footnotes to decode.
