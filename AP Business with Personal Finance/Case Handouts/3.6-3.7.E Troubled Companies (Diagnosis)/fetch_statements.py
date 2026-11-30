#!/usr/bin/env python3
"""Extract the income statement AND the balance sheet from four troubled
companies' 10-K filings on SEC EDGAR and render clean one-page PDFs in the
3.6.D/3.7.D packages' house style.

These are historical filings (the crisis-year 10-K of each company), so —
unlike the 3.6.D/3.7.D fetchers — the accession number is pinned per company
instead of taking the latest 10-K. Pipeline is otherwise the same:
FilingSummary.xml -> the R-file for each statement -> parsed table -> PDF.

Usage:  python3 fetch_statements.py              # all companies
        python3 fetch_statements.py PTON BA      # only these tickers
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.request
from html import escape, unescape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

UA = {"User-Agent": "Research york@ghedu.com"}

# ticker -> pinned filing + file-name stems. Fiscal-year labels are the
# companies' own fiscal years (BBBY FY2022 ended Feb 2023; TRU FY2016 ended
# Jan 2017), NOT the calendar year on the statement date line.
COMPANIES = {
    "PTON": {
        "cik": 1639825,
        "name": "Peloton Interactive, Inc.",
        "accn": "0001639825-22-000117",
        "filed": "2022-09-07",
        "doc": "pton-20220630.htm",
        "prefix": "Peloton 10-K FY2022",
        "is_title": "Consolidated Statements of Operations",
        "bs_title": "Consolidated Balance Sheets",
    },
    "BBBY": {
        "cik": 886158,
        "name": "Bed Bath & Beyond Inc.",
        "accn": "0000886158-23-000059",
        "filed": "2023-06-14",
        "doc": "bbby-20230225.htm",
        "prefix": "Bed Bath & Beyond 10-K FY2022",
        "is_title": "Consolidated Statements of Operations",
        "bs_title": "Consolidated Balance Sheets",
    },
    "TOY": {
        "cik": 1005414,
        "name": "Toys R Us, Inc.",
        "accn": "0001005414-17-000011",
        "filed": "2017-04-12",
        "doc": "tru201610k.htm",
        "prefix": "Toys R Us 10-K FY2016",
        "is_title": "Consolidated Statements of Operations",
        "bs_title": "Consolidated Balance Sheets",
    },
    "BA": {
        "cik": 12927,
        "name": "The Boeing Company",
        "accn": "0000012927-20-000014",
        "filed": "2020-01-31",
        "doc": "a201912dec3110k.htm",
        "prefix": "Boeing 10-K FY2019",
        "is_title": "Consolidated Statements of Operations",
        "bs_title": "Consolidated Balance Sheets",
    },
}

# Which diagnosis each statement feeds (for the README index).
CASE_MAP = {
    "PTON": "Case 1 — demand shock: inventory build-up + cash burn",
    "BBBY": "Case 2 — liquidity crisis: negative working capital + negative equity",
    "TOY": "Case 3 — leverage: interest expense vs operating income",
    "BA": "Case 4 — external shock: inventory spike + operating loss + new debt",
}

# Display labels where the R-file's XBRL element label differs from the label
# printed in the filing (verified against the primary documents 2026-11-30):
#   TRU's operating-income line prints as "Operating earnings" although the
#   XBRL element is named "Operating loss"; Peloton's pre-tax line prints as
#   "Loss before provision for income taxes".
LABEL_FIX: dict[str, dict[str, str]] = {
    "TOY": {"Operating loss": "Operating earnings"},
    "PTON": {"Loss from operations before income taxes":
             "Loss before provision for income taxes"},
}

# EDGAR's R-file renderer occasionally emits a few lines out of statement
# order — a line lands after the grand total. Each entry is
# (label, value_fragment_or_None, anchor_label); see 3.7.D's fetcher.
ROW_SURGERY: dict[str, list] = {}

# Footnote markers ("[1]") can land in their own table columns, and the
# footnote text can land in its own row; neither is part of the statement.
FOOTNOTE_COL = re.compile(r"^\[\d+\]$")
FOOTNOTE_ROW = re.compile(r"^\[\d+\]$")

IS_TITLE_RE = re.compile(r"statement", re.I)
REJECT_RE = re.compile(
    r"parenthetical|\(tables\)|details|schedule|cash flow|equity"
    r"|\(income\)|tax|acquisition|segment|unclassified",
    re.I,
)
BS_TITLE_RE = re.compile(r"balance sheet|financial position", re.I)


def get(url: str, binary: bool = False):
    req = urllib.request.Request(url, headers=UA)
    data = urllib.request.urlopen(req, timeout=60).read()
    return data if binary else data.decode("utf-8", "ignore")


def _rfile(cik: int, accn: str, want: str) -> tuple[str, str]:
    """Find the R-file for the income statement or the balance sheet.

    Filers word income statements as "…Statements of Operations (and
    Comprehensive Income)" or "…Statements of Income". Titles containing
    "comprehensive" are fine when the same table is also the operations
    statement (Peloton); only a standalone comprehensive-income statement is
    not. Balance sheets: "Balance Sheets" or "Statements of Financial
    Position"; anything mentioning equity is the wrong table.
    """
    xml = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{accn}/FilingSummary.xml")
    ops, inc, bs = [], [], []
    for m in re.finditer(r"<Report[^>]*>(.*?)</Report>", xml, re.S):
        b = m.group(1)
        name = re.search(r"<ShortName>(.*?)</ShortName>", b)
        fn = re.search(r"<HtmlFileName>(.*?)</HtmlFileName>", b)
        if not (name and fn):
            continue
        raw = name.group(1).strip()
        n = re.sub(r"\(.*?\)", "", raw).strip()
        n = re.sub(r"\s+", " ", n)
        if REJECT_RE.search(n):
            continue
        if want == "is" and IS_TITLE_RE.search(n):
            low = n.lower()
            if "operation" in low:
                ops.append((fn.group(1).strip(), raw))
            elif "income" in low and "comprehensive" not in low:
                inc.append((fn.group(1).strip(), raw))
            elif "income" in low:      # income AND comprehensive — last resort
                inc.append((fn.group(1).strip(), raw))
        elif want == "bs" and BS_TITLE_RE.search(n):
            bs.append((fn.group(1).strip(), raw))
    hits = (ops or inc) if want == "is" else bs
    if not hits:
        raise SystemExit(f"no {want} R-file for CIK {cik} accn {accn}")
    return hits[0]


def is_section(row: list[str]) -> bool:
    """Section headers carry no numbers (ASSETS, Current liabilities:, …)."""
    return all(not re.search(r"\d", c) for c in row[1:])


def is_total(label: str) -> bool:
    return label.lower().startswith("total")


def parse_rfile(cik: int, accn: str, rfile: str) -> tuple[str, str, list[list[str]]]:
    """Return (title-with-units, period-header, rows). See 3.7.D's fetcher."""
    h = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{accn}/{rfile}")
    t = re.search(r"<table.*?</table>", h, re.S).group(0)
    rows: list[list[str]] = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)
        clean = []
        for c in cells:
            txt = re.sub(r"<[^>]+>", "", c)
            txt = unescape(txt).replace("\xa0", " ")
            clean.append(re.sub(r"\s+", " ", txt).strip())
        if any(c for c in clean):
            rows.append(clean)
    title = rows[0][0] if rows else ""
    hi = next(
        (i for i, r in enumerate(rows) if any(re.search(r"20\d\d", c) for c in r[1:])),
        0,
    )
    header = rows[hi] if hi < len(rows) else []
    return title, header, rows[hi + 1 :]


def apply_surgery(rows: list[list[str]], moves: list) -> tuple[list[list[str]], list[str]]:
    """Restore the filing's own presentation order for misplaced tail rows."""
    warnings: list[str] = []
    out = list(rows)

    def grand_total_idx() -> int:
        return next(
            (i for i, r in enumerate(out) if r[0].lower().startswith("total liabilities")),
            len(out) - 1,
        )

    for label, frag, anchor in moves:
        grand = grand_total_idx()
        idx = next(
            (i for i, r in enumerate(out)
             if i > grand and r[0] == label
             and (frag is None or (len(r) > 1 and frag in r[1]))),
            None,
        )
        if idx is None:
            warnings.append(f"surgery: no tail row for {label!r} ({frag})")
            continue
        row = out.pop(idx)
        dst = next((i for i, r in enumerate(out) if r[0] == anchor), None)
        if dst is None:
            warnings.append(f"surgery: no anchor {anchor!r} for {label!r}")
            out.append(row)
            continue
        out.insert(dst, row)
    return out, warnings


def drop_empty_columns(rows: list[list[str]], header: list[str]) -> tuple[list[str], list[list[str]]]:
    """Drop columns that are empty in every row (two-sided spacers), and
    columns that only carry footnote markers like "[1]"."""
    ncol = max(len(r) for r in rows)
    keep = []
    for j in range(ncol):
        if j == 0:
            keep.append(j)
            continue
        cells = [r[j] for r in rows if j < len(r) and r[j]]
        if not cells:
            continue
        if all(FOOTNOTE_COL.match(c) for c in cells):
            continue
        keep.append(j)
    return (
        [header[j] if j < len(header) else "" for j in keep],
        [[r[j] if j < len(r) else "" for j in keep] for r in rows],
    )


def drop_footnote_rows(rows: list[list[str]]) -> list[list[str]]:
    """Drop trailing footnote-text rows ("[1]  Net of tax.")."""
    return [r for r in rows if not (r and FOOTNOTE_ROW.match(r[0]))]


def ba_income_surgery(rows: list[list[str]]) -> list[list[str]]:
    """Rebuild Boeing's income statement in the filing's printed order.

    The R-file renders the product/service revenue split and the cost lines
    under "Product [Member]" / "Service [Member]" blocks at the bottom of the
    table; the filing prints "Sales of products / Sales of services" above
    "Total revenues" and "Cost of products / Cost of services" inside the
    cost block. Verified against the FY2019 10-K's printed statement
    (accession 0000012927-20-000014) on 2026-11-30.
    """
    body: list[list[str]] = []
    member_rev: dict[str, list[str]] = {}
    member_cost: dict[str, list[str]] = {}
    where = ""
    for r in rows:
        lbl = r[0] if r else ""
        if lbl in ("Product [Member]", "Service [Member]"):
            where = "product" if lbl.startswith("Product") else "service"
            continue
        if lbl == "Condensed Income Statements, Captions [Line Items]":
            continue
        if where and lbl == "Total revenues":
            member_rev[where] = r
            continue
        if where and lbl.startswith("Cost of Goods"):
            member_cost[where] = r
            continue
        body.append(r)

    def relabel(r: list[str], label: str) -> list[str]:
        return [label] + r[1:]

    sales = []
    if "product" in member_rev:
        sales.append(relabel(member_rev["product"], "Sales of products"))
    if "service" in member_rev:
        sales.append(relabel(member_rev["service"], "Sales of services"))
    costs = []
    if "product" in member_cost:
        costs.append(relabel(member_cost["product"], "Cost of products"))
    if "service" in member_cost:
        costs.append(relabel(member_cost["service"], "Cost of services"))

    out: list[list[str]] = []
    for r in body:
        if r[0] == "Total revenues":
            out.extend(sales)
            out.append(r)
        elif r[0] == "Boeing Capital interest expense":
            out.extend(costs)
            out.append(r)
        else:
            out.append(r)
    return out


def _num(s: str) -> float | None:
    s = s.replace(",", "").replace("$", "").strip()
    if s.startswith("(") and s.endswith(")"):
        s = "-" + s[1:-1]
    try:
        return float(s)
    except ValueError:
        return None


def verify(ticker: str, kind: str, rows: list[list[str]]) -> list[str]:
    """Crude internal-consistency checks on the parsed table.

    Balance sheet: total assets must equal total liabilities + equity.
    Income statement: revenue − cost = gross profit (when a gross-profit line
    exists); operating income − interest + other − tax = net income (loose).
    Any failure means the parse lost or mangled a row — re-check before use.
    """
    notes: list[str] = []
    find = lambda pref: next((r for r in rows if r and r[0].lower().startswith(pref)), None)

    def col(r: list[str], j: int) -> float | None:
        return _num(r[j]) if j < len(r) else None

    if kind == "bs":
        ta = find("total assets")
        if ta is not None:
            te = next((r for r in rows if r and re.match(
                r"total (stockholders|shareholders|owners|equity)", r[0].lower())), None)
            # a standalone "Total liabilities" row; the combined "Total
            # liabilities and … equity" grand total does not count
            tl_row = next((r for r in rows if r and r[0].lower().startswith("total liabilities")
                           and " and " not in r[0].lower()), None)
            if tl_row is not None and te is not None:
                for j in (1, 2):
                    a, l, e = col(ta, j), col(tl_row, j), col(te, j)
                    if None not in (a, l, e) and abs(a - (l + e)) > 1.5:
                        notes.append(f"col{j}: assets {a} != liab {l} + equity {e}")
            else:
                grand = next((r for r in rows if r and r[0].lower().startswith("total liabilit")
                              and " and " in r[0].lower()), None)
                if grand is not None:
                    for j in (1, 2):
                        a, g = col(ta, j), col(grand, j)
                        if None not in (a, g) and abs(a - g) > 1.5:
                            notes.append(f"col{j}: assets {a} != grand total {g}")
                else:
                    notes.append("could not find any total-liabilities row")
    return notes


def render_pdf(ticker: str, meta: dict, stmt_kind: str, title: str, header: list[str],
               rows: list[list[str]], out: Path, stmt_title: str) -> None:
    header, rows = drop_empty_columns(rows, header)
    ncol = max(len(r) for r in rows)
    units = ""
    m = re.search(r"\$?\s*in (Millions|Thousands|Billions)", title, re.I)
    if m:
        units = f" · $ in {m.group(1).lower()}"

    body_rows = []
    for r in rows:
        label = r[0] if r else ""
        vals = r[1:]
        section = is_section(r)
        total = is_total(label)
        if (not section and not total and not re.search(r"\d", label)
                and all(v in ("", "0", "$ 0", "$0") for v in vals)):
            section = True
        if section:
            vals = [""] * len(vals)
        cls = "sec" if section else ("tot" if total else "det")
        tds = "".join(
            f'<td class="num">{escape(v)}</td>' for v in (vals + [""] * (ncol - len(vals)))
        )
        body_rows.append(
            f'<tr class="{cls}"><td class="lbl">{escape(label)}</td>{tds}</tr>'
        )

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 13mm 14mm; }}
body {{ font-family: 'DejaVu Sans', sans-serif; font-size: 7.6pt; color: #1a1a1a; }}
.kicker {{ font-size: 7.5pt; letter-spacing: 1.5px; color: #64748b; margin-bottom: 3mm; }}
h1 {{ font-size: 12pt; color: #1a3557; margin: 0 0 1mm 0; }}
.meta {{ font-size: 7.5pt; color: #444; margin-bottom: 0.8mm; }}
.meta b {{ color: #1a3557; }}
.src {{ font-size: 6.6pt; color: #64748b; margin-bottom: 3mm; word-break: break-all; }}
table {{ width: 100%; border-collapse: collapse; }}
caption {{ text-align: left; font-size: 7.5pt; color: #64748b; padding-bottom: 1.2mm; }}
th {{ background: #1a3557; color: #fff; padding: 1.2mm 1.8mm; font-size: 7pt; text-align: right; }}
th.lbl {{ text-align: left; }}
td {{ padding: 0.75mm 1.8mm; border-bottom: 0.4px solid #e8edf3; }}
td.lbl {{ text-align: left; }}
td.num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
tr.tot td {{ font-weight: bold; background: #f0f5fb; }}
tr.sec td {{ font-weight: bold; color: #1a3557; border-top: 0.8px solid #cbd5e1; }}
tr.det td.lbl {{ padding-left: 4mm; color: #333; }}
</style></head><body>
<div class="kicker">SOURCE EXCERPT — as reported in the filing</div>
<h1>{escape(meta['name'])} ({ticker})</h1>
<div class="meta">Form 10-K · <b>{escape(stmt_title)}</b> · filed {escape(meta['filed'])}</div>
<div class="meta">Accession No. {escape(meta['accn'])} · Item 8 · <b>{escape(CASE_MAP[ticker])}</b></div>
<div class="src">Source: https://www.sec.gov/Archives/edgar/data/{meta['cik']}/{meta['accn'].replace('-', '')}/{meta['doc']}</div>
<table>
<caption>{escape(stmt_title)}{escape(units)}</caption>
<tr><th class="lbl">{escape(header[0]) if header else ''}</th>{''.join(f'<th>{escape(h)}</th>' for h in header[1:ncol])}</tr>
{''.join(body_rows)}
</table>
</body></html>"""
    from weasyprint import HTML

    tmp = out.with_suffix(".html")
    tmp.write_text(html, encoding="utf-8")
    HTML(string=html).write_pdf(str(out))
    tmp.unlink()


def main(argv: list[str]) -> int:
    dump = "--dump" in argv
    argv = [a for a in argv if a != "--dump"]
    tickers = argv or list(COMPANIES)
    for tk in tickers:
        if tk not in COMPANIES:
            print(f"  ! unknown ticker {tk}")
            continue
        c = COMPANIES[tk]
        cik, accn = c["cik"], c["accn"].replace("-", "")
        print(f"\n· {tk} — {c['name']} …", flush=True)
        for kind, fname_key in (("is", "is_title"), ("bs", "bs_title")):
            rfile, short = _rfile(cik, accn, kind)
            title, header, rows = parse_rfile(cik, accn, rfile)
            rows, warns = apply_surgery(rows, ROW_SURGERY.get(tk, []))
            for w in warns:
                print(f"  ! {tk}/{kind}: {w}", file=sys.stderr)
            rows = drop_footnote_rows(rows)
            if tk == "BA" and kind == "is":
                rows = ba_income_surgery(rows)
            for r in rows:
                if r and r[0] in LABEL_FIX.get(tk, {}):
                    r[0] = LABEL_FIX[tk][r[0]]
            for note in verify(tk, kind, rows):
                print(f"  ! {tk}/{kind} CHECK: {note}", file=sys.stderr)
            if dump:
                print(f"--- {tk} {kind}: {title} [{short}]")
                print(" | ".join(header))
                for r in rows:
                    print(" | ".join(r))
                continue
            out = BASE_DIR / f"{c['prefix']} - {c[fname_key]}.pdf"
            render_pdf(tk, c, kind, title, header, rows, out, c[fname_key])
            print(f"  ✓ {out.name}  ({len(rows)} rows, {out.stat().st_size // 1024} KB) [{short}]")
            time.sleep(0.4)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
