---
type: handout-index
unit: 3
topic: 3.6 + 3.7 (cross-topic diagnosis practice)
last_updated: 2026-11-30
---

# 3.6-3.7.E — Troubled companies: read the problem off the two statements

**Purpose:** classroom practice in **spotting a company in trouble from the income statement and the balance sheet** — the application layer on top of [[3.6.D Annual Report Excerpts]] (income statements) and [[3.7.D Annual Report Excerpts]] (balance sheets), and the direct lead-in to 3.7.B's three indications (positive net worth · sufficient working capital · debt comparable to similar businesses) and to 3.9's ethics of financial reporting. Four **famous** real companies, each frozen at its crisis-year 10-K, each with a different signature illness; plus a four-company triage sheet where the statements alone rank the outcomes the same way history did.

Everything here is **verified against the filings' own statements** (rendered R-files from SEC EDGAR, re-rendered as one-page PDFs like the 3.6.D/3.7.D packages). Every figure on the question sheets was checked against the statement on its face.

---

## 1. The four cases

| Case | Company · frozen filing | Signature illness (what the two statements show) | The one-line tell |
|---|---|---|---|
| **1** | **Peloton** FY2022 (10-K filed 2022-09-07, FYE Jun 30, 2022) | Income statement breaks first: pandemic demand plan meets reality | Gross margin **36.2% → 19.5%**, inventory **+17.9%** while sales **−10.9%** — yet current ratio still 2.38 |
| **2** | **Bed Bath & Beyond** FY2022 (10-K filed 2023-06-14, FYE Feb 25, 2023) | Balance sheet breaks first: all three 3.7.B indications fail at once | Current ratio **0.44**, equity **−$2.8bn**, cash down **85%** in one year |
| **3** | **Toys R Us** FY2016 (10-K filed 2017-04-12, FYE Jan 28, 2017) | Debt eats the business: operations fine, financing fatal | Operating earnings **460** vs interest expense **457** — interest cover **1.01** |
| **4** | **Boeing** FY2019 (10-K filed 2020-01-31, FYE Dec 31, 2019) | External shock visible in both statements at once | Revenue **−24.3%** while inventory **+22.5%**; debt **nearly doubled**; equity **+410 → (8,300)** |
| **Triage** | all four, key lines unified to $M | Ranking + rule-refinement | Statements rank the outcomes exactly as history did |

Each case kills on a **different statement**: Cases 1 on the income statement, Case 2 on the balance sheet, Case 3 below the operating line, Case 4 across both. Three of the four carry **negative equity for three different reasons** (buyouts · buybacks+dividends · losses+buybacks) — that comparison is the Triage sheet's C2.

## 2. The statements (all from EDGAR; one I/S + one B/S per company)

| File | Company · statement date | Accession No. | Feeds |
|---|---|---|---|
| `Peloton 10-K FY2022 - Consolidated Statements of Operations.pdf` | Peloton Interactive · 3 years to Jun 30, 2022 | 0001639825-22-000117 | Case 1 · Triage |
| `Peloton 10-K FY2022 - Consolidated Balance Sheets.pdf` | · Jun 30, 2022 vs 2021 | ″ | Case 1 · Triage |
| `Bed Bath & Beyond 10-K FY2022 - Consolidated Statements of Operations.pdf` | Bed Bath & Beyond · 3 years to Feb 25, 2023 | 0000886158-23-000059 | Case 2 · Triage |
| `Bed Bath & Beyond 10-K FY2022 - Consolidated Balance Sheets.pdf` | · Feb 25, 2023 vs 2022 | ″ | Case 2 · Triage |
| `Toys R Us 10-K FY2016 - Consolidated Statements of Operations.pdf` | Toys "R" Us · 3 years to Jan 28, 2017 | 0001005414-17-000011 | Case 3 · Triage |
| `Toys R Us 10-K FY2016 - Consolidated Balance Sheets.pdf` | · Jan 28, 2017 vs 2016 | ″ | Case 3 · Triage |
| `Boeing 10-K FY2019 - Consolidated Statements of Operations.pdf` | The Boeing Company · 3 years to Dec 31, 2019 | 0000012927-20-000014 | Case 4 · Triage |
| `Boeing 10-K FY2019 - Consolidated Balance Sheets.pdf` | · Dec 31, 2019 vs 2018 | ″ | Case 4 · Triage |

**Units differ by filer — itself a teaching point:** Peloton/Toys R Us/Boeing report in **$ millions**; Bed Bath & Beyond reports in **$ thousands** (flagged on its sheet; the Triage sheet converts to $M).

## 3. Question sheets (teacher versions, with answers)

| Sheet | Time · marks | Focus | AP tie-in |
|---|---|---|---|
| `Peloton FY2022 - Diagnosis Question Sheet (with answers).md` | 35 · 40 | margin collapse · the inventory paradox · "dying of profit vs dying of cash" | 3.6 margins · 3.7.A.5 trend |
| `Bed Bath & Beyond FY2022 - Diagnosis Question Sheet (with answers).md` | 35 · 40 | the three 3.7.B indications, all failing · cash countdown | 3.7.B.1-B.3 |
| `Toys R Us FY2016 - Diagnosis Question Sheet (with answers).md` | 35 · 40 | operations vs financing · interest cover · negative equity | 3.6 below-the-line · 3.7.B.2 debt |
| `Boeing FY2019 - Diagnosis Question Sheet (with answers).md` | 35 · 40 | a shock in both statements · tax benefit ≠ health · debt doubling | 3.6·3.7 linkage |
| `Four-Company Triage (PTON BBBY TOY BA) - Comparison Question Sheet (with answers).md` | 35 · 40 | dashboard · signature matching · rank the outcomes · refine KP5-7's rule | synthesis |
| `News Reading Pack (BBBY + Boeing) - Discussion Sheet (with answers).md` | 45–50 · discussion | six contemporaneous news articles + statements read side by side; guiding questions mapping news sentences to statement lines | 3.6↔3.7 seam (Q12 costs→inventory→COGS) · media literacy |

Each sheet: given-data tables (condensed from the paired statement PDFs) → sections A–D with mark allocations → `**Total:**` → `## ANSWERS (teacher · students stop here)` with model answers + teaching notes → a **reveal** section (what actually happened, with verified later-10-K figures) → 中文教学提示（易错点）. Students are told to diagnose **from the statements only** and to commit to predictions before the reveal.

**Ready to hand out:** `Student PDF/*.pdf` — questions only, name/class/date lines, no answers (verified answer-free). `Teacher PDF/*.pdf` — same pages, then the answers behind a TEACHER COPY break (Chinese blocks render via Noto Sans CJK). The student `.md` sources in `Student/` carry the same numbers as the teacher sheets — **change a number and you must change both**.

## 4. Classroom sequences

**One period, jigsaw (80 min):** four groups, one case sheet each (30 min) → 2-minute group reports ("our company is dying of ___; the number that gave it away is ___") → Triage sheet D1+D2 as the plenary vote (20 min) → reveal (10 min).

**One period, single case (40–45 min):** Case 2 (BBBY) or Case 3 (TRU) — the most self-contained. The other cases work as homework.

**Two periods:** Cases 1+2 in period 1 (income-statement-first vs balance-sheet-first), Cases 3+4 + Triage in period 2.

**Sequencing in the course:** best used in the Dec 7–11 week, after 3.7 completes (3.7.B's three indications must be taught first — Cases 2/3 and Triage B depend on them). Case 4 and Triage D3 also preview 3.9 (ethics: what statements reveal before the news does).

## 4b. News reading pack (added 2026-11-30)

A second modality for Cases 2 and 4: students read **the statements and the contemporaneous news together**. The six articles (all CNBC, free, verified 2026-11-30, each from the time of the event):

| # | Date | Article | URL |
|---|---|---|---|
| 1 | 2023-01-05 | BBBY warns of potential bankruptcy (going-concern warning) | `https://www.cnbc.com/2023/01/05/bed-bath-beyond-shares-plummet-as-company-warns-of-deeper-financial-troubles.html` |
| 2 | 2023-01-26 | BBBY defaults on credit line, can't pay debts | `https://www.cnbc.com/2023/01/26/bed-bath-and-beyond-warns-it-doesnt-have-cash-to-pay-debts.html` |
| 3 | 2023-04-23 | BBBY files for bankruptcy protection | `https://www.cnbc.com/2023/04/23/bed-bath-beyond-files-for-bankruptcy-protection.html` |
| 4 | 2019-03-17 | After two fatal crashes, the world turned on the FAA (grounding) | `https://www.cnbc.com/2019/03/17/two-boeing-737-fatal-plane-crashes-the-world-turns-on-the-faa.html` |
| 5 | 2019-12-17 | Boeing suspends 737 MAX production | `https://www.cnbc.com/2019/12/17/boeing-shares-fall-after-company-suspends-737-max-production.html` |
| 6 | 2020-01-29 | Boeing Q4 2019: first annual loss since 1997 | `https://www.cnbc.com/2020/01/29/boeing-ba-earnings-q4-2019.html` |

Cross-checked against the statements: article #6's "$636 million loss" and "$10.46 billion profit" are exactly the net lines on our Boeing income statement; article #3's court figures ($4.4bn assets / $5.2bn debts) are the **November** balance sheet, not our February one — a built-in lesson that news numbers carry dates. Assembly: print the four statement PDFs + the six articles (print-to-PDF from the links) + the Discussion Sheet. CN 直链以校园网实测为准；打不开时用打印件或 AP 通稿替代（apnews.com 2023-04-23 "Struggling Bed Bath & Beyond files for bankruptcy protection"）。

## 5. Board-ready: the dashboard in one table

| | Peloton FY22 | BBBY FY22 | Toys R Us FY16 | Boeing FY2019 |
|---|---|---|---|---|
| Revenue change | −10.9% | −32.1% | −2.2% | −24.3% |
| Gross margin (prior yr) | 19.5% (36.2%) | 22.7% (31.6%) | 35.6% (35.8%) | 5.8% (19.4%) |
| Operating result | (2,734) | (2,776) | **+460** | (1,975) |
| Interest expense | 43 | 110 | **457** | 722 |
| Working capital | +1,529 | **−1,399** | +651 | +4,917 |
| Current ratio | 2.38 | **0.44** | 1.24 | 1.05 |
| Total equity | +592.9 | **−2,800** | **−1,292** | **−8,300** |
| Died? | survived, shrank | **Ch.11 2023-04-23** | **Ch.11 2017-09-18** | survived, lost $11.9bn in 2020 |

## 6. Sources and data integrity

Primary documents (all on EDGAR):

| Company | URL |
|---|---|
| Peloton FY2022 10-K | `https://www.sec.gov/Archives/edgar/data/1639825/000163982522000117/pton-20220630.htm` |
| Bed Bath & Beyond FY2022 10-K | `https://www.sec.gov/Archives/edgar/data/886158/000088615823000059/bbby-20230225.htm` |
| Toys R Us FY2016 10-K | `https://www.sec.gov/Archives/edgar/data/1005414/000100541417000011/tru201610k.htm` |
| Boeing FY2019 10-K | `https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm` |
| Peloton FY2023 / FY2026 10-K (reveal figures) | `.../000163982523000132/pton-20230630.htm` · `.../000163982526000038/pton-20260630.htm` |
| Boeing FY2020 / FY2024 10-K (reveal figures) | `.../000001292721000011/ba-20201231.htm` · `.../000001292725000015/ba-20241231.htm` |

**Verified quirks (re-check if you re-pull):**

- **Label fixes vs the XBRL renderer** (the filing's printed label was checked in the primary document): Toys R Us' operating line prints **"Operating earnings"** (the R-file says "Operating loss"); Peloton's pre-tax line prints **"Loss before provision for income taxes"**. `LABEL_FIX` in `fetch_statements.py` restores them.
- **Boeing's income statement** renders in the R-file with the product/service revenue split and cost lines under segment member blocks at the bottom; `ba_income_surgery()` rebuilds the filing's printed order (Sales of products/services → Total revenues → Cost of products/services → …). The 4,466 subtotal is labelled "Gross profit" by the XBRL renderer (the filing prints it unlabeled). "Total costs and expenses" is Boeing's cost-of-products+services subtotal — G&A and R&D sit below the gross-profit line.
- **Footnote markers** ("[1]" columns/rows, Toys R Us & Boeing balance sheets) are stripped by the fetcher.
- **BBBY's retained earnings** 9,666,091 → 225,058 exceeds the year's net loss: the difference (5,942,467) sits in the two equity-statement rows "Conversion of Series A convertible preferred stock" (2,980,160) and "Exercise of Common Stock Warrants" (2,962,307) — the Feb-2023 rescue financing — plus +235 of forfeited dividends. The roll foots exactly. Only needed if a student asks.
- Reveal figures (Peloton FY2023/FY2026, Boeing FY2020/FY2024) were pulled from those later filings' own statements on 2026-11-30. Figures marked ⚠ in the sheets are public-knowledge context not re-verified from filings.

**Regenerating:**

```bash
python3 fetch_statements.py            # re-pull the 8 statement PDFs (pinned accessions)
python3 fetch_statements.py --dump BA  # print parsed tables for checking (no weasyprint needed)
python3 make_student_sheets.py         # rebuild Student/ from the teacher sheets
python3 build_question_sheets.py       # rebuild Student PDF/ and Teacher PDF/
```

PDF rendering needs a python with weasyprint **plus pandoc on PATH**. On this box the default python3 (3.14) has no weasyprint; the working interpreter is a pinned 3.13 venv:

```bash
uv venv --python 3.13 /tmp/pdfenv
uv pip install --python /tmp/pdfenv/bin/python --index-url https://pypi.tuna.tsinghua.edu.cn/simple weasyprint pypdf
```

`build_question_sheets.py` auto-detects `/tmp/pdfenv/bin/python` if the system python lacks weasyprint. `/tmp` may be cleared on reboot — re-run the two lines above if the PDFs stop building.

## 7. Extension ideas (not built)

- **J.C. Penney FY2019** (same era as BBBY: slow five-year revenue slide + leverage) — a fifth case if you want two flavours of retail decline.
- **WeWork FY2022** (huge operating losses + lease liabilities) — adds "the lease is the debt".
- **Luckin Coffee FY2019** (revenue growing while cash drains) — the "too good to be true" case; pairs with 3.9.
- **Enron FY2000 / WorldCom FY2001** — save for 3.9 Ethics and Financial Reporting (the fraud cases; the statements alone needed footnotes to decode).
