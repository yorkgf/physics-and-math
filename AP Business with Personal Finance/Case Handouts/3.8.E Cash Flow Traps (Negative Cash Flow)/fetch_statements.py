#!/usr/bin/env python3
"""Pull the CONSOLIDATED STATEMENTS OF CASH FLOWS out of four companies'
crisis-year 10-K filings on SEC EDGAR and render clean one-page PDFs in the
3.6.D / 3.7.D / 3.6-3.7.E house style.

Pipeline is the same as the sibling fetchers:
FilingSummary.xml -> the R-file for the cash flow statement -> parsed table ->
one-page PDF. The only additions here are
  * a `cf` statement selector ("Statements of Cash Flows");
  * cash-flow footings checks (`verify_cf`): O + I + F (+ FX) = net change,
    and beginning cash + net change = ending cash.

Usage:  python3 fetch_statements.py              # all companies
        python3 fetch_statements.py NFLX WE      # only these tickers
        python3 fetch_statements.py --dump XLE   # print parsed table(s)
"""
from __future__ import annotations

import re
import subprocess
import sys
import time
from html import escape, unescape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

UA = "Guohua Education Research york@ghedu.com"

# ticker -> pinned filing. Fiscal-year labels are the companies' own fiscal
# years, NOT the calendar year on the statement date line (Sears FY2017 ended
# 2018-02-03 and was filed 2018-03-23).
COMPANIES = {
    "NFLX": {
        "cik": 1065280,
        "name": "Netflix, Inc.",
        "accn": "0001065280-20-000040",
        "filed": "2020-01-29",
        "doc": "form10kq419.htm",
        "prefix": "Netflix 10-K FY2019",
        "cf_title": "Consolidated Statements of Cash Flows",
    },
    "SHLD": {
        "cik": 1310067,
        "name": "Sears Holdings Corporation",
        "accn": "0001310067-18-000006",
        "filed": "2018-03-23",
        "doc": "shld201710k.htm",
        "prefix": "Sears Holdings 10-K FY2017",
        "cf_title": "Consolidated Statements of Cash Flows",
    },
    "WE": {
        "cik": 1813756,
        "name": "WeWork Inc.",
        "accn": "0001813756-23-000016",
        "filed": "2023-03-29",
        "doc": "we-20221231.htm",
        "prefix": "WeWork 10-K FY2022",
        "cf_title": "Consolidated Statements of Cash Flows",
    },
    "SAVE": {
        "cik": 1498710,
        "name": "Spirit Airlines, Inc.",
        "accn": "0001498710-24-000117",
        "filed": "2024-02-09",
        "doc": "save-20231231.htm",
        "prefix": "Spirit Airlines 10-K FY2023",
        "cf_title": "Consolidated Statements of Cash Flows",
        # The filing prints the statement "(In thousands)" but XBRL facts are
        # in dollars, so the R-file renders 447,464,000 where the printed page
        # says 447,464. Divide by 1,000 so the PDF matches the printed page.
        "scale": 1000,
        "units": "thousands",
    },
}

CASE_MAP = {
    "NFLX": "Case 1 — profitable yet cash-negative, on purpose (survived)",
    "SHLD": "Case 2 — paying the bills by selling the store (Ch. 11, 2018)",
    "WE": "Case 3 — borrowing to cover operations (Ch. 11, 2023)",
    "SAVE": "Case 4 — a cash countdown in a fixed-cost business (Ch. 11, 2024)",
}

# Display labels where the R-file's XBRL element label differs from the label
# printed in the filing. Verified against the primary documents when re-pulling.
LABEL_FIX: dict[str, dict[str, str]] = {}

# Rows the R-file emits after the grand total that belong elsewhere, or that
# are memorandum lines we render in their own bottom block. Kept explicit so a
# re-pull that changes them fails loudly instead of silently.
SECTION_LABEL = re.compile(r"[A-Za-z]")
# A *header* row that opens a memorandum block at the foot of the statement.
# Only headers switch the style — "Non-cash interest expense" is an ordinary
# operating line and must stay in normal type.
SUPPLEMENTAL_RE = re.compile(
    r"^(supplemental|cash payments for|cash paid for|cash paid during|"
    r"non-?cash (transactions|investing|financing|activities)|"
    r"supplemental cash flow)",
    re.I,
)

CF_HDR_RE = re.compile(r"(years? ended|months? ended|\b20\d\d\b)", re.I)
NUM_RE = re.compile(r"^\s*(\(\s*)?[\d,]+")

# Emphasised rows: the three section subtotals, the net-change line, the
# opening/closing cash roll, and the FX line. Deliberately NOT any label that
# merely starts with "cash and cash equivalents" — WeWork's reconciliation block
# has four such rows and only the roll lines should stand out.
TOTAL_RE = re.compile(
    r"^(net cash (provided|used|flows)|"
    r"(net )?(increase|decrease) \(?(increase|decrease)?\)? in cash|"
    r"cash.*(beginning|end) of (year|period)|"
    r"effect of (exchange|foreign))",
    re.I,
)

# XBRL renders section headers with a trailing " [Abstract]".
ABSTRACT_RE = re.compile(r"\s*\[Abstract\]$", re.I)


def get(url: str, binary: bool = False, attempts: int = 4):
    """Fetch through curl, with retries.

    urllib intermittently fails the TLS handshake to sec.gov from this box;
    curl is reliable, and EDGAR's fair-access policy wants a stated UA.
    """
    last = ""
    for n in range(attempts):
        r = subprocess.run(
            ["curl", "-sS", "--compressed", "-m", "60", "-H", f"User-Agent: {UA}", url],
            capture_output=True,
        )
        if r.returncode == 0 and r.stdout:
            return r.stdout if binary else r.stdout.decode("utf-8", "ignore")
        last = r.stderr.decode("utf-8", "ignore").strip()
        time.sleep(1.5 * (n + 1))
    raise SystemExit(f"fetch failed: {url}\n{last}")


def _rfile(cik: int, accn: str, want: str) -> tuple[str, str]:
    """Find the R-file for the cash flow statement.

    Filers word it "Consolidated Statements of Cash Flows", "Statements of Cash
    Flows", sometimes "Condensed Consolidated Statements of Cash Flows". Reject
    the XBRL detail report ("… (Details)"), anything mentioning equity or
    parenthetical, and the cover-page cash row.
    """
    xml = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{accn}/FilingSummary.xml")
    hits: list[tuple[str, str]] = []
    for m in re.finditer(r"<Report[^>]*>(.*?)</Report>", xml, re.S):
        b = m.group(1)
        name = re.search(r"<ShortName>(.*?)</ShortName>", b)
        fn = re.search(r"<HtmlFileName>(.*?)</HtmlFileName>", b)
        if not (name and fn):
            continue
        raw = name.group(1).strip()
        n = re.sub(r"\(.*?\)", "", raw).strip()
        n = re.sub(r"\s+", " ", n)
        if re.search(r"parenthetical|\(tables\)|details|schedule|equity", n, re.I):
            continue
        if want == "cf" and re.search(r"cash flow", n, re.I):
            hits.append((fn.group(1).strip(), raw))
    if not hits:
        raise SystemExit(f"no {want} R-file for CIK {cik} accn {accn}")
    return hits[0]


def parse_rfile(cik: int, accn: str, rfile: str) -> tuple[str, list[str], list[list[str]]]:
    h = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{accn}/{rfile}")
    t = re.search(r"<table.*?</table>", h, re.S).group(0)
    rows: list[list[str]] = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)
        clean = []
        for c in cells:
            txt = re.sub(r"<[^>]+>", "", c)
            txt = unescape(txt).replace("\xa0", " ")
            txt = re.sub(r"\s+", " ", txt).strip()
            # Footnote markers ("[1]") occupy a cell of their own in SOME rows,
            # which would shift those rows one column right against rows that
            # lack one. Neutralise rather than delete, so every row keeps the
            # same width and drop_empty_columns() can remove the marker column.
            if FOOTNOTE_COL.match(txt):
                txt = ""
            clean.append(txt)
        if any(c for c in clean):
            rows.append(clean)
    title = rows[0][0] if rows else ""
    hi = next((i for i, r in enumerate(rows) if any(re.search(r"20\d\d", c) for c in r[1:])), 0)
    header = rows[hi] if hi < len(rows) else []
    return title, header, rows[hi + 1:]


FOOTNOTE_COL = re.compile(r"^\[\d+\]$")
FOOTNOTE_ROW = re.compile(r"^\[\d+\]$")

def normalize_widths(header: list[str], rows: list[list[str]]):
    """Right-align every row to the widest row.

    A footnote-marker cell that exists in some rows and not others leaves those
    rows one cell short, and the header row is often short too. Because the
    value columns always sit at the END of a row, padding the missing cells in
    right after the label restores the alignment (label | v1 | v2 | v3).
    """
    ncol = max([len(r) for r in rows] + [len(header)])

    def pad_row(r):
        if len(r) >= ncol:
            return r
        # one missing cell = the footnote-marker slot, just right of the label
        return [r[0]] + [""] * (ncol - len(r)) + r[1:]

    # the header omits the (empty) label column entirely, so pad it at the front
    hdr = [""] * (ncol - len(header)) + header if len(header) < ncol else header
    return hdr, [pad_row(r) for r in rows]


def drop_empty_columns(rows, header):
    ncol = max(len(r) for r in rows)
    keep = []
    for j in range(ncol):
        if j == 0:
            keep.append(j)
            continue
        cells = [r[j] for r in rows if j < len(r) and r[j]]
        if not cells or all(FOOTNOTE_COL.match(c) for c in cells):
            continue
        keep.append(j)
    return (
        [header[j] if j < len(header) else "" for j in keep],
        [[r[j] if j < len(r) else "" for j in keep] for r in rows],
    )


def drop_footnote_rows(rows):
    return [r for r in rows if not (r and FOOTNOTE_ROW.match(r[0]))]


PARAGRAPH_MIN = 60


def drop_paragraph_rows(rows):
    """Drop the footnote paragraphs that sit under the statement table.

    They render as a very long value cell ("Holdings received cash proceeds of
    $2.7 billion …") — footnotes, not lines of the statement. Long *labels* are
    legitimate, so only the value cells are tested here.
    """
    return [r for r in rows if not any(len(c) >= PARAGRAPH_MIN for c in r[1:])]


def is_section(row: list[str]) -> bool:
    """Header rows: no numbers, and not the statement title row."""
    return all(not re.search(r"\d", c) for c in row[1:])


def is_total(label: str) -> bool:
    return bool(TOTAL_RE.match(label.strip()))


def _num(s: str) -> float | None:
    s = s.replace(",", "").replace("$", "").strip()
    if s.startswith("(") and s.endswith(")"):
        s = "-" + s[1:-1]
    s = s.replace("\u2014", "").replace("—", "")
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def verify_cf(rows: list[list[str]]) -> list[str]:
    """Foot the statement the way a reader would (3.8.A.5's five-line skeleton).

    For every period column with numbers:
      net cash from operating + investing + financing (+ FX) = net change
      beginning cash + net change = ending cash
    Any failure means the parse dropped or doubled a row.
    """
    notes: list[str] = []

    def find(pat: str, start: int = 0) -> tuple[int, list[str]] | tuple[None, None]:
        for i in range(start, len(rows)):
            if re.match(pat, rows[i][0].strip(), re.I):
                return i, rows[i]
        return None, None

    op = find(r"net cash (provided|used|(used in|provided by))")
    op_i, op_r = op
    if op_r is None:
        return ["no 'net cash provided/used by operating activities' row"]
    fin_i, fin_r = find(r"net cash (provided|used|(used in|provided by))", op_i + 1)
    if fin_r is None:
        return ["no investing/financing subtotal rows"]

    inv_i, inv_r = find(r"net cash (provided|used|(used in|provided by))", op_i + 1)
    # inv_i is the investing subtotal because it is the first one after op
    ncols = max(len(r) for r in rows)
    for j in range(1, ncols):
        try:
            o, i, f = _num(op_r[j]), _num(inv_r[j]), _num(fin_r[j])
        except IndexError:
            continue
        if None in (o, i, f):
            continue
        fx = 0.0
        _, fx_r = find(r"effect of (exchange|foreign)")
        if fx_r is not None and j < len(fx_r):
            v = _num(fx_r[j])
            fx = v if v is not None else 0.0
        _, chg_r = find(r"net (increase|decrease)|increase (decrease) in cash")
        _, beg_r = find(r"cash (and cash equivalents|, cash equivalents)(,| at)? "
                        r"(beginning|start)")
        _, end_r = find(r"cash (and cash equivalents|, cash equivalents)(,| at)? "
                        r"(end|at end)")
        if chg_r is None or beg_r is None or end_r is None:
            continue
        c, b, e = _num(chg_r[j]), _num(beg_r[j]), _num(end_r[j])
        if None in (c, b, e):
            continue
        if abs((o + i + f + fx) - c) > 1.5:
            notes.append(
                f"col{j}: O {o:,.0f} + I {i:,.0f} + F {f:,.0f} + FX {fx:,.0f}"
                f" = {o+i+f+fx:,.0f} != net change {c:,.0f}"
            )
        if abs((b + c) - e) > 1.5:
            notes.append(f"col{j}: begin {b:,.0f} + change {c:,.0f} != end {e:,.0f}")
    return notes


def rescale(rows: list[list[str]], div: int) -> list[list[str]]:
    """Divide every numeric value cell by `div`, keeping $ signs and parens."""
    out = []
    for r in rows:
        new = [r[0]]
        for c in r[1:]:
            m = re.match(r"^(\$\s*)?(\(?)([\d,]+)\)?$", c.strip())
            if not m:
                new.append(c)
                continue
            v = float(m.group(3).replace(",", "")) / div
            txt = f"{v:,.0f}"
            if m.group(2) or c.strip().startswith("("):
                txt = f"({txt})"
            new.append((m.group(1) or "") + txt)
        out.append(new)
    return out


def render_pdf(ticker: str, meta: dict, title: str, header: list[str],
               rows: list[list[str]], out: Path, stmt_title: str) -> None:
    header, rows = drop_empty_columns(rows, header)
    ncol = max(len(r) for r in rows)
    units = ""
    m = re.search(r"\$?\s*(in|amounts in) (Millions|Thousands|Billions)", title, re.I)
    if m:
        units = f" · $ in {m.group(2).lower()}"
    elif meta.get("units"):
        units = f" · $ in {meta['units']}"

    body_rows = []
    mode = "normal"
    for r in rows:
        label = ABSTRACT_RE.sub("", r[0]) if r else ""
        vals = r[1:]
        section = is_section(r)
        total = is_total(label)
        if (not section and not total and not re.search(r"\d", label)
                and all(v in ("", "0", "$ 0", "$0") for v in vals)):
            section = True
        if section:
            mode = "sup" if SUPPLEMENTAL_RE.match(label) else "normal"
        if mode == "sup" and not section:
            cls = "sup"
        else:
            cls = "sec" if section else ("tot" if total else "det")
        if section:
            vals = [""] * len(vals)
        tds = "".join(
            f'<td class="num">{escape(v)}</td>' for v in (vals + [""] * (ncol - len(vals)))
        )
        body_rows.append(f'<tr class="{cls}"><td class="lbl">{escape(label)}</td>{tds}</tr>')

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 12mm 14mm; }}
body {{ font-family: 'DejaVu Sans', sans-serif; font-size: 7.4pt; color: #1a1a1a; }}
.kicker {{ font-size: 7.5pt; letter-spacing: 1.5px; color: #64748b; margin-bottom: 3mm; }}
h1 {{ font-size: 12pt; color: #1a3557; margin: 0 0 1mm 0; }}
.meta {{ font-size: 7.5pt; color: #444; margin-bottom: 0.8mm; }}
.meta b {{ color: #1a3557; }}
.src {{ font-size: 6.6pt; color: #64748b; margin-bottom: 3mm; word-break: break-all; }}
table {{ width: 100%; border-collapse: collapse; }}
caption {{ text-align: left; font-size: 7.5pt; color: #64748b; padding-bottom: 1.2mm; }}
th {{ background: #1a3557; color: #fff; padding: 1.2mm 1.8mm; font-size: 6.9pt; text-align: right; white-space: nowrap; }}
th.lbl {{ text-align: left; }}
td {{ padding: 0.6mm 1.8mm; border-bottom: 0.4px solid #e8edf3; }}
td.lbl {{ width: 52%; }}
td.lbl {{ text-align: left; }}
td.num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
tr.tot td {{ font-weight: bold; background: #f0f5fb; }}
tr.sec td {{ font-weight: bold; color: #1a3557; border-top: 0.8px solid #cbd5e1; }}
tr.det td.lbl {{ padding-left: 4mm; color: #333; }}
tr.sup td {{ color: #6b7280; font-style: italic; }}
tr.sup td.lbl {{ padding-left: 4mm; }}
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
<p style="font-size:6.8pt;color:#64748b;margin-top:3mm">
Italic rows at the bottom are the filing's <b>supplemental disclosures</b> — memorandum only, already
counted inside the sections above. Do not add them again.</p>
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
        rfile, short = _rfile(cik, accn, "cf")
        title, header, rows = parse_rfile(cik, accn, rfile)
        header, rows = normalize_widths(header, rows)
        rows = drop_footnote_rows(rows)
        rows = drop_paragraph_rows(rows)
        if c.get("scale"):
            rows = rescale(rows, c["scale"])
            header = [header[0]] + [h for h in header[1:]]
        for r in rows:
            if r and r[0] in LABEL_FIX.get(tk, {}):
                r[0] = LABEL_FIX[tk][r[0]]
        for note in verify_cf(rows):
            print(f"  ! {tk}/cf CHECK: {note}", file=sys.stderr)
        if dump:
            print(f"--- {tk} cf: {title} [{short}]")
            print(" | ".join(header))
            for r in rows:
                print(" | ".join(r))
            continue
        out = BASE_DIR / f"{c['prefix']} - {c['cf_title']}.pdf"
        render_pdf(tk, c, title, header, rows, out, c["cf_title"])
        print(f"  ✓ {out.name}  ({len(rows)} rows, {out.stat().st_size // 1024} KB) [{short}]")
        time.sleep(0.4)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
