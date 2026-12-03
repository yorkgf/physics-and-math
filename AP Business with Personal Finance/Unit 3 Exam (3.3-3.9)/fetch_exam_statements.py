#!/usr/bin/env python3
"""Fetch the three primary statements (IS / BS / CF) for the companies used by the
Unit 3 final exam, straight out of SEC EDGAR, and dump them as JSON for the
question generator.

Same pipeline as the 3.6.D / 3.7.D / 3.8.E fetchers:
  submissions API -> latest 10-K accession -> FilingSummary.xml -> the R-file
  for the statement -> parsed table (label + value columns).

Output: exam_data/<TICKER>.json
  { "ticker", "name", "cik", "accn", "filed", "doc", "source",
    "statements": { "is": {...}, "bs": {...}, "cf": {...} } }
each statement = { "title", "rfile", "header": [...], "rows": [[label, v1, v2, ...]] }

Verification is done by exam_build.py (footings), not here.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from html import escape, unescape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "exam_data"
UA = "Guohua Education Research york@ghedu.com"

# ticker -> (cik, display name, pinned accession or None for "latest 10-K")
COMPANIES = {
    "AAPL": (320193, "Apple Inc.", None),
    "DAL": (27904, "Delta Air Lines, Inc.", None),
    "WMT": (104169, "Walmart Inc.", None),
    "NKE": (320187, "NIKE, Inc.", None),
    "MCD": (63908, "McDonald's Corporation", None),
    # WeWork is pinned to FY2022 — the same filing the 3.8.E package already uses
    # (accession 0001813756-23-000016), so the exam and the case handouts agree.
    "WE": (1813756, "WeWork Inc.", "0001813756-23-000016"),
}


def get(url: str, attempts: int = 4) -> str:
    """curl, with retries (urllib's TLS handshake to sec.gov is flaky here)."""
    last = ""
    for n in range(attempts):
        r = subprocess.run(
            ["curl", "-sS", "--compressed", "-m", "60", "-H", f"User-Agent: {UA}", url],
            capture_output=True,
        )
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode("utf-8", "ignore")
        last = r.stderr.decode("utf-8", "ignore").strip()
        time.sleep(1.5 * (n + 1))
    raise SystemExit(f"fetch failed: {url}\n{last}")


def latest_10k(cik: int) -> dict:
    d = json.loads(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))
    r = d["filings"]["recent"]
    for form, acc, date, doc in zip(r["form"], r["accessionNumber"], r["filingDate"], r["primaryDocument"]):
        if form == "10-K":
            return {"accn": acc, "filed": date, "doc": doc, "name": d["name"].title(), "cik": cik}
    raise SystemExit(f"no 10-K for CIK {cik}")


def pick_rfile(cik: int, accn: str, kind: str) -> tuple[str, str]:
    """Find the R-file for one statement kind.

    kind: 'is' | 'bs' | 'cf'
    Filers word the statements differently, so match on the phrase and reject
    parentheticals / details / schedules / the XBRL "Statements of ..." roll-up
    tables that carry no numbers.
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
        n = re.sub(r"\s+", " ", n).lower()
        if re.search(r"parenthetical|details|\(tables\)|schedule", n):
            continue
        if kind == "is":
            ok = re.search(r"statements? of (consolidated )?(income|operations)", n) or re.search(
                r"income and comprehensive", n
            )
        elif kind == "bs":
            ok = re.search(r"balance sheet", n) or re.search(r"financial position", n)
        else:
            ok = re.search(r"cash flow", n)
        if ok:
            hits.append((fn.group(1).strip(), raw))
    if not hits:
        raise SystemExit(f"no {kind} R-file for CIK {cik} accn {accn}")
    return hits[0]


def parse_rfile(cik: int, accn: str, rfile: str) -> tuple[str, list[str], list[list[str]]]:
    h = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{accn}/{rfile}")
    m = re.search(r"<table.*?</table>", h, re.S)
    if not m:
        raise SystemExit(f"no table in {rfile}")
    rows: list[list[str]] = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", m.group(0), re.S):
        cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)
        clean = []
        for c in cells:
            txt = re.sub(r"<[^>]+>", "", c)
            txt = unescape(txt).replace("\xa0", " ")
            clean.append(re.sub(r"\s+", " ", txt).strip())
        if any(c for c in clean):
            rows.append(clean)
    title = rows[0][0] if rows else ""
    hi = next((i for i, r in enumerate(rows) if any(re.search(r"20\d\d", c) for c in r[1:])), 0)
    header = rows[hi]
    return title, header, rows[hi + 1:]


FOOTNOTE_COL = re.compile(r"^\[\d+\]$")


def normalize_widths(header: list[str], rows: list[list[str]]):
    ncol = max([len(r) for r in rows] + [len(header)])
    pad = lambda r: r if len(r) >= ncol else [r[0]] + [""] * (ncol - len(r)) + r[1:]
    hdr = ([""] * (ncol - len(header)) + header) if len(header) < ncol else header
    return hdr, [pad(r) for r in rows]


def drop_empty_columns(header: list[str], rows: list[list[str]]):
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


def merge_abstract_triples(rows: list[list[str]]) -> list[list[str]]:
    """United-style R-files render one line as two label-only rows + a value row."""
    def is_section(r):
        return all(not re.search(r"\d", c) for c in r[1:])

    out, i = [], 0
    while i < len(rows):
        cur = rows[i]
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        nxt2 = rows[i + 2] if i + 2 < len(rows) else None
        if nxt and nxt2 and is_section(cur) and is_section(nxt) and not is_section(nxt2) and cur[0] != nxt[0]:
            out.append([cur[0]] + nxt2[1:])
            i += 3
            continue
        out.append(cur)
        i += 1
    return out


def clean_rows(rows: list[list[str]]) -> list[list[str]]:
    """Drop footnote rows, long paragraph rows, and abstract labels."""
    out = []
    for r in rows:
        if not r or not r[0]:
            continue
        if FOOTNOTE_COL.match(r[0].strip()):
            continue
        if any(len(c) >= 60 for c in r[1:]):
            continue
        r = [re.sub(r"\s*\[Abstract\]$", "", c) for c in r]
        out.append(r)
    return out


def main(argv: list[str]) -> int:
    tickers = argv or list(COMPANIES)
    OUT_DIR.mkdir(exist_ok=True)
    for tk in tickers:
        cik, name, pinned = COMPANIES[tk]
        meta = {"accn": pinned, "cik": cik, "name": name}
        if pinned:
            # pinned filing: primary document name is not needed for the source line
            acc = pinned.replace("-", "")
            xml = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/FilingSummary.xml")
            m = re.search(r"<Report[^>]*>.*?<HtmlFileName>(.*?)</HtmlFileName>.*?</Report>", xml, re.S)
            meta["doc"] = "we-20221231.htm" if tk == "WE" else ""
            meta["filed"] = "2023-03-29" if tk == "WE" else ""
        else:
            meta.update(latest_10k(cik))
            acc = meta["accn"].replace("-", "")

        print(f"· {tk} — {name} …", flush=True)
        statements = {}
        for kind in ("is", "bs", "cf"):
            rfile, short = pick_rfile(cik, acc, kind)
            title, header, rows = parse_rfile(cik, acc, rfile)
            header, rows = normalize_widths(header, rows)
            rows = merge_abstract_triples(rows)
            rows = clean_rows(rows)
            header, rows = drop_empty_columns(header, rows)
            statements[kind] = {"title": title, "short": short, "rfile": rfile, "header": header, "rows": rows}
            print(f"    {kind}: {short} → {len(rows)} rows")
            time.sleep(0.35)

        payload = {
            "ticker": tk,
            "name": name,
            "cik": cik,
            "accn": meta["accn"],
            "filed": meta["filed"],
            "doc": meta["doc"],
            "source": f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/",
            "statements": statements,
        }
        (OUT_DIR / f"{tk}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  ✓ exam_data/{tk}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
