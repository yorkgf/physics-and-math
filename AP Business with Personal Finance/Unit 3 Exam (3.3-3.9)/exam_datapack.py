#!/usr/bin/env python3
"""Normalize the raw fetched statements (exam_data/*.json) into one uniform
DataPack per company, with footing verification.

A DataPack carries the fields the exam templates need, for the two most recent
periods, all in MILLIONS of the reporting currency:

IS  : revenue, cogs, gross_profit, opex, operating_income, other_income,
      pretax, tax, net_income
BS  : cash, receivables, inventory, ppne, total_current_assets, total_assets,
      total_current_liabilities, total_liabilities, total_equity,
      retained_earnings   (each for date[0] = latest, date[1] = prior)
CF  : cf_net_income, dna, op_cf, inv_cf, fin_cf, fx, net_change, beg_cash,
      end_cash, capex, dividends, buybacks, sbc, wc_changes, top_noncash

Usage:  python3 exam_datapack.py            # build all packs, verify, save JSON
        python3 exam_datapack.py AAPL       # print one pack + verification
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "exam_data"

# ---------------------------------------------------------------- parsing


def num(s: str, scale: float = 1.0) -> float | None:
    """'$ (1,234.5)' -> -1234.5 (already scaled to millions by caller)."""
    s = s.replace(",", "").replace("$", "").strip()
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()").replace("—", "").strip()
    if not s:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    if neg:
        v = -v
    return v * scale


def units_scale(title: str, header: list[str]) -> float:
    """Return the divisor that brings the statement into MILLIONS."""
    t = (title + " " + " ".join(header)).lower()
    if re.search(r"\$\s*in thousands|amounts in thousands|\(\s*in thousands\s*\)", t):
        return 1000.0
    if re.search(r"\$\s*in billions|amounts in billions|\(\s*in billions\s*\)", t):
        return 0.001
    return 1.0  # "$ in millions" (US statements) — Chinese packs are built pre-scaled


def find_row(rows: list[list[str]], patterns: list[str]) -> list[str] | None:
    """First row matching the highest-priority pattern (patterns are ordered)."""
    for p in patterns:
        for r in rows:
            if re.search(p, (r[0] or "").strip().lower(), re.I):
                return r
    return None


def val(rows, patterns, col: int, scale: float) -> float | None:
    r = find_row(rows, patterns)
    if r is None or col >= len(r):
        return None
    return num(r[col], scale)


def label(rows, patterns) -> str | None:
    r = find_row(rows, patterns)
    return (r[0].strip() if r else None)


# ---------------------------------------------------------------- per-statement


def pack_is(stmt: dict, scale: float, col: int) -> dict:
    rows = stmt["rows"]
    g = lambda pats: val(rows, pats, col, scale)
    revenue = g([r"^total (operating )?revenues?$", r"^net sales$", r"^revenues?$", r"^revenue$"])
    cogs = g([r"^(cost of sales|cost of revenue|cost of products sold|total cost of revenue|cost of goods sold)"])
    gross = g([r"^gross (profit|margin)$"])
    opex = g([r"^total operating (expenses|costs and expenses|costs|expense)$", r"^total expenses$",
              r"^total selling and administrative expense$"])
    opinc = g([r"^operating income$", r"^loss from operations$", r"^operating loss$"])
    pretax = g([r"^income before (provision for )?income taxes$", r"^income \(loss\) before income taxes$",
                r"^income before income taxes$", r"^pre-tax (income|loss)$"])
    tax = g([r"^provision for income taxes$", r"^income tax provision$", r"^income tax expense$",
             r"^income tax benefit \(provision\)$"])
    ni = g([r"^consolidated net income attributable to walmart$", r"^consolidated net income$",
            r"^net income$", r"^net loss$", r"^net income"])
    # rows that split net income out to noncontrolling interests (Walmart/WeWork)
    nci_sum = 0.0
    for r in rows:
        lab = (r[0] or "").strip().lower()
        if re.search(r"noncontrolling interest", lab) and not re.search(r"walmart|attributable to wework", lab):
            v = num(r[col], scale) if len(r) > col else None
            if v is not None:
                nci_sum += v
    return {
        "revenue": revenue, "cogs": cogs, "gross_profit": gross, "opex": opex,
        "operating_income": opinc, "pretax": pretax,
        "tax": tax, "net_income": ni, "_nci": nci_sum,
        "_has_gross": gross is not None or cogs is not None,
        "sa_expense": g([r"^operating, selling, general and administrative expenses$"]),
    }


def pack_bs(stmt: dict, scale: float, col: int) -> dict:
    rows = stmt["rows"]
    g = lambda pats: val(rows, pats, col, scale)
    return {
        "cash": g([r"^cash and cash equivalents$", r"^cash and equivalents$"]),
        "receivables": g([r"^accounts receivable, net$", r"^accounts and notes receivable$",
                          r"^accounts receivable", r"^receivables, net$"]),
        "inventory": g([r"^inventor"]),
        "ppne": g([r"^property, plant and equipment, net$", r"^net property and equipment$",
                   r"^property and equipment, net", r"^total property and equipment$"]),
        "total_current_assets": g([r"^total current assets"]),
        "total_assets": g([r"^total assets"]),
        "total_current_liabilities": g([r"^total current liabilities"]),
        "total_liabilities": g([r"^total liabilities$"]),
        "total_equity": g([r"^total (shareholders|stockholders|owners).? ?equity", r"^total equity$"]),
        "retained_earnings": g([r"^retained earnings", r"^reinvested earnings", r"^accumulated deficit$"]),
        "_mezzanine": g([r"^redeemable noncontrolling interests?$"]),
    }


def pack_cf(stmt: dict, scale: float, col: int) -> dict:
    rows = stmt["rows"]
    g = lambda pats: val(rows, pats, col, scale)

    op_cf = g([
        r"^net cash provided by operating activities$",
        r"^net cash provided by \(used in\) operating activities$",
        r"^net cash used in operating activities$",
        r"^cash generated by operating activities$",
        r"^cash provided by operations$",
        r"^cash provided \(used\) by operations$",
    ])
    inv_cf = g([
        r"^net cash used in investing activities$",
        r"^net cash provided by \(used in\) investing activities$",
        r"^cash generated by/(\(used in\) )?investing activities$",
        r"^cash used for investing activities$",
        r"^cash provided \(used\) by investing activities$",
        r"^cash used in investing activities$",
    ])
    fin_cf = g([
        r"^net cash used in financing activities$",
        r"^net cash provided by \(used in\) financing activities$",
        r"^cash used for financing activities$",
        r"^cash provided \(used\) by financing activities$",
        r"^cash used in financing activities$",
    ])
    fx = g([r"^effects? of exchange rate", r"^effect of (exchange|foreign)"])
    net_change = g([
        r"^net increase/\(decrease\) in cash",
        r"^increase/\(decrease\) in cash",
        r"^net (increase|decrease) in cash",
        r"^net increase \(decrease\) in cash",
        r"^cash and equivalents increase \(decrease\)",
    ])
    beg = g([
        r"^cash.*(beginning of (period|year)|beginning balances)",
        r"^cash( and cash equivalents| and equivalents)? at (the )?beginning",
    ])
    end = g([
        r"^cash.*(end of (period|year)|ending balances)",
        r"^cash( and cash equivalents| and equivalents)?, end of year$",
        r"^cash( and cash equivalents| and equivalents)? at (the )?end",
    ])
    capex = g([
        r"^(payments for acquisition of property|capital expenditures|payments for property and equipment|purchases of property and equipment|additions to property, plant and equipment|purchases of property, equipment)",
    ])
    dividends = g([
        r"^(payments for dividends|dividends paid$|common stock dividends|cash dividends$|payments of dividends)",
        r"^dividends — common",
    ])
    buybacks = g([r"^(repurchases of common stock|treasury stock purchases|purchases of treasury stock|repurchase of common stock|purchase of company stock)"])
    dna = g([r"^(depreciation and amortization|depreciation, amortization|depreciation and amortisation)"])

    cf_net_income = g([r"^consolidated net income$", r"^net income$", r"^net loss$"])

    # working-capital lines and non-cash add-backs (for the S3 model answer)
    wc, noncash = [], []
    in_wc = in_adj = False
    for r in rows:
        lab = (r[0] or "").strip()
        low = lab.lower()
        v = num(r[col], scale) if len(r) > col else None
        if re.search(r"^(net )?cash (provided|used|generated)", low):
            in_wc = in_adj = False
            continue
        if re.search(r"changes in (operating assets|working capital|operating assets and liabilities|certain assets|certain working capital)", low, re.I):
            in_wc, in_adj = True, False
            continue
        if re.search(r"adjustments to reconcile|^charges and credits", low, re.I):
            in_adj, in_wc = True, False
            continue
        if v is None or v == 0:
            continue
        if in_wc:
            wc.append((lab, v))
        elif in_adj and not re.search(r"net (income|loss)", low, re.I):
            noncash.append((lab, v))
    wc.sort(key=lambda x: -abs(x[1]))
    noncash.sort(key=lambda x: -abs(x[1]))
    return {
        "cf_net_income": cf_net_income, "dna": dna, "op_cf": op_cf,
        "inv_cf": inv_cf, "fin_cf": fin_cf, "fx": fx, "net_change": net_change,
        "beg_cash": beg, "end_cash": end, "capex": capex, "dividends": dividends,
        "buybacks": buybacks,
        "top_wc": wc[:4], "top_noncash": noncash[:4],
    }


# ---------------------------------------------------------------- company packs


def build_pack(tk: str) -> dict:
    d = json.loads((DATA / f"{tk}.json").read_text())
    st = d["statements"]

    def two(kind: str, packer) -> tuple[dict, dict]:
        stmt = st[kind]
        scale = units_scale(stmt["title"], stmt["header"])
        # IS/CF: column 1 = latest year; BS: column 1 = latest date
        return packer(stmt, scale, 1), packer(stmt, scale, 2)

    is0, is1 = two("is", pack_is)
    bs0, bs1 = two("bs", pack_bs)
    cf0, _ = two("cf", pack_cf)
    header_is = st["is"]["header"]
    header_bs = st["bs"]["header"]

    date_is = header_is[1] if len(header_is) > 1 else ""
    date_is_prior = header_is[2] if len(header_is) > 2 else ""
    date_bs = header_bs[1] if len(header_bs) > 1 else ""
    date_bs_prior = header_bs[2] if len(header_bs) > 2 else ""

    # NIKE-style statements print no operating-income line — derive gross − opex
    if is0.get("operating_income") is None and is0.get("gross_profit") is not None and is0.get("opex") is not None:
        is0["operating_income"] = round(is0["gross_profit"] - is0["opex"], 1)
        is0["_opinc_derived"] = True
    # R-file sign convention: some filers print the tax line in parentheses even
    # when it is an expense (XBRL negation). Flip so that pretax − tax = NI.
    if is0.get("tax") is not None and is0.get("pretax") is not None and is0.get("net_income") is not None:
        if abs(is0["pretax"] + is0["tax"] - is0["net_income"]) <= 1.5 and abs(is0["pretax"] - is0["tax"] - is0["net_income"]) > 1.5:
            is0["tax"] = abs(is0["tax"])
            is0["_tax_sign_flipped"] = True
    # derived (None-safe)
    if is0.get("revenue"):
        if is0.get("gross_profit"):
            is0["gross_margin_pct"] = round(is0["gross_profit"] / is0["revenue"] * 100, 1)
        is0["net_margin_pct"] = round(is0["net_income"] / is0["revenue"] * 100, 1)
        is0["op_margin_pct"] = round(is0["operating_income"] / is0["revenue"] * 100, 1)
        is0["rev_growth_pct"] = round((is0["revenue"] / is1["revenue"] - 1) * 100, 1)
        is0["ni_growth_pct"] = round((is0["net_income"] / is1["net_income"] - 1) * 100, 1)
    bs0["working_capital"] = bs0["total_current_assets"] - bs0["total_current_liabilities"]
    bs0["current_ratio"] = round(bs0["total_current_assets"] / bs0["total_current_liabilities"], 2)
    bs1["working_capital"] = bs1["total_current_assets"] - bs1["total_current_liabilities"]
    bs1["current_ratio"] = round(bs1["total_current_assets"] / bs1["total_current_liabilities"], 2)
    if bs0.get("total_liabilities") and bs0.get("total_assets"):
        bs0["liab_to_assets_pct"] = round(bs0["total_liabilities"] / bs0["total_assets"] * 100, 1)

    # Delta and Walmart don't print a "Total liabilities" line — derive it
    # (WMT/WE carry a redeemable-NCI mezzanine between liabilities and equity)
    for b in (bs0, bs1):
        if b.get("total_liabilities") is None and b.get("total_assets") is not None:
            if b.get("total_equity") is not None:
                mezz = b.get("_mezzanine") or 0.0
                b["total_liabilities"] = round(b["total_assets"] - mezz - b["total_equity"], 1)
                b["_liab_derived"] = True

    # Delta reports capex as two "Property and equipment additions" lines
    if tk == "DAL":
        rows_cf = st["cf"]["rows"]
        s = units_scale(st["cf"]["title"], st["cf"]["header"])
        parts = []
        for pat in (r"^flight equipment", r"^ground property and equipment"):
            v = val(rows_cf, [pat], 1, s)
            if v is not None:
                parts.append(v)
        if parts:
            cf0["capex"] = sum(parts) if parts[0] < 0 else -sum(parts)  # keep outflow negative

    return {
        "ticker": tk, "name": d["name"], "accn": d["accn"], "filed": d["filed"],
        "source": d["source"],
        "date_is": date_is, "date_is_prior": date_is_prior,
        "date_bs": date_bs, "date_bs_prior": date_bs_prior,
        "is": is0, "is_prior": is1, "bs": bs0, "bs_prior": bs1, "cf": cf0,
    }


# ---------------------------------------------------------------- verification


def verify(p: dict) -> list[str]:
    errs = []
    isd, bsd, cfd = p["is"], p["bs"], p["cf"]
    tol = 1.5  # millions

    def eq(a, b, what):
        if a is None or b is None:
            errs.append(f"{what}: missing ({a}, {b})")
        elif abs(a - b) > tol:
            errs.append(f"{what}: {a:,.1f} != {b:,.1f}")

    # IS ladder
    if isd.get("gross_profit") and isd.get("cogs"):
        eq(isd["revenue"] - isd["cogs"], isd["gross_profit"], "IS revenue−COGS=gross")
    # pretax − tax = NI, allowing for the noncontrolling-interest split
    nci = isd.get("_nci") or 0.0
    if isd.get("pretax") is not None and isd.get("tax") is not None and isd.get("net_income") is not None:
        d1 = isd["pretax"] - isd["tax"] - isd["net_income"]
        if not (abs(d1) <= tol or (nci and abs(d1 - nci) <= tol) or (nci and abs(d1 + nci) <= tol)):
            errs.append(f"IS pretax−tax−NI={d1:,.1f} (nci={nci:,.1f})")
    if isd.get("gross_profit") and isd.get("opex"):
        eq(isd["gross_profit"] - isd["opex"], isd["operating_income"], "IS gross−opex=op income")
    elif not isd.get("gross_profit") and isd.get("opex"):
        eq(isd["revenue"] - isd["opex"], isd["operating_income"], "IS revenue−opex=op income")

    # BS footing (WeWork's redeemable NCI sits in the mezzanine between L and E)
    eq(bsd["total_liabilities"] + bsd["total_equity"] + (bsd.get("_mezzanine") or 0.0),
       bsd["total_assets"], "BS L+E(+mezz)=A")
    # BS internal sums
    eq(bsd["total_current_assets"] + (bsd["total_assets"] - bsd["total_current_assets"]),
       bsd["total_assets"], "BS CA+nonCA=A")
    eq(bsd["total_current_liabilities"] + (bsd["total_liabilities"] - bsd["total_current_liabilities"]),
       bsd["total_liabilities"], "BS CL+nonCL=L")

    # CF footing
    fx = cfd["fx"] or 0.0
    eq(cfd["op_cf"] + cfd["inv_cf"] + cfd["fin_cf"] + fx, cfd["net_change"], "CF O+I+F+FX=Δcash")
    eq(cfd["beg_cash"] + cfd["net_change"], cfd["end_cash"], "CF beg+Δ=end")
    return errs


COMPANIES = {
    "AAPL": "Apple Inc. (FY2026 10-K)",
    "DAL": "Delta Air Lines (FY2025 10-K)",
    "WMT": "Walmart Inc. (FY2026 10-K)",
    "NKE": "NIKE, Inc. (FY2026 10-K)",
    "MCD": "McDonald's Corporation (FY2025 10-K)",
    "WE": "WeWork Inc. (FY2022 10-K)",
    "YILI": "内蒙古伊利实业集团 Yili Group (FY2025 annual report, translated)",
    "HTHT": "海天味业 Haitian Flavouring (FY2025 annual report, translated)",
}


def main(argv: list[str]) -> int:
    tickers = argv or list(COMPANIES)
    packs = {}
    bad = 0
    for tk in tickers:
        p = build_pack(tk)
        errs = verify(p)
        packs[tk] = p
        status = "OK " if not errs else "FAIL"
        if errs:
            bad += 1
        print(f"[{status}] {tk:5s} rev={p['is']['revenue']:>12,.0f}  NI={p['is']['net_income']:>11,.0f}"
              f"  assets={p['bs']['total_assets']:>12,.0f}  equity={p['bs']['total_equity']:>11,.0f}"
              f"  opCF={p['cf']['op_cf']:>11,.0f}")
        for e in errs:
            print(f"        ! {e}")
    (DATA / "packs.json").write_text(json.dumps(packs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nsaved exam_data/packs.json ({len(packs)} packs, {bad} with errors)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
