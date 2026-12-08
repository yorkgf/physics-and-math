#!/usr/bin/env python3
"""Build the 7 parallel versions (A–G) of the Unit 3 final exam (CED 3.3–3.9).

Each version is anchored on one company's REAL consolidated statements
(6 US 10-Ks from EDGAR + 2 A-share annual reports translated to English):

    A Apple FY2026 · B Delta FY2025 · C Walmart FY2026 · D NIKE FY2026
    E McDonald's FY2025 · F Yili FY2025 (A-share, EN) · G Haitian FY2025 (A-share, EN)

Structure of every paper (100 points, 90 min / 75 min answering):
    Section A — 30 multiple-choice × 2 = 60
    Section B — 4 short-answer × 10 = 40
Every numeric MC option and SA model answer is COMPUTED from the company's
pack (exam_data/packs.json), never hand-typed, and every pack is footing-
verified (A = L + E; O + I + F + FX = Δcash; beg + Δ = end; IS ladder).

Usage:  python3 exam_build.py            # build all 7 versions + key + PDFs
        python3 exam_build.py --no-pdf   # markdown only
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "exam_data"
OUT = BASE  # papers land in this folder

VERSIONS = [  # (version letter, pack key, short name used in stems)
    ("A", "AAPL", "Apple"),
    ("B", "DAL", "Delta"),
    ("C", "WMT", "Walmart"),
    ("D", "NKE", "Nike"),
    ("E", "MCD", "McDonald's"),
    ("F", "YILI", "Yili"),
    ("G", "HTHT", "Haitian"),
]

# ---------------------------------------------------------------- formatting


def cur(pack) -> str:
    return "CNY" if pack.get("currency") == "CNY" else "US$"


def m(v, dp=0) -> str:
    """Millions with commas; negatives in accounting parentheses."""
    if v is None:
        return "—"
    s = f"{abs(v):,.{dp}f}"
    return f"({s})" if v < 0 else s


def pc(v, dp=1) -> str:
    return "—" if v is None else f"{v:.{dp}f}%"


def fy(pack) -> str:
    if pack.get("currency") == "CNY":
        return "FY2025"
    yr = re.search(r"(20\d\d)", pack["date_is"])
    return f"FY{yr.group(1)}" if yr else "FY-latest"


def fy_prior(pack) -> str:
    if pack.get("currency") == "CNY":
        return "FY2024"
    yr = re.search(r"(20\d\d)", pack["date_is_prior"])
    return f"FY{yr.group(1)}" if yr else "FY-prior"


def u(pack) -> str:
    """Unit phrase for stems."""
    return "CNY million" if pack.get("currency") == "CNY" else "US$ million"


# ---------------------------------------------------------------- MC items
#
# Each builder returns: (topic, concept, stem, [correct, d1, d2, d3], working)
# Option 0 is the correct answer; the paper shuffles and relabels A–D.


def mc_c1(P):  # 3.3 managerial vs financial accountants
    return ("3.3", "managerial vs financial accountants",
            "Who is the PRIMARY audience of the reports a **financial accountant** prepares?",
            ["External stakeholders — shareholders, investors and lenders",
             "Internal stakeholders — managers making plans for the next quarter",
             "The company's marketing department, for advertising decisions",
             "The company's suppliers, for negotiating payment terms"],
            "CED 3.3.B.3")


def mc_c2(P):  # 3.3 GAAP
    n = P["name"].split("(")[0].strip()
    return ("3.3", "GAAP disclosure requirement",
            f"{n} is a public company, so its financial reporting falls under GAAP. Which statement best "
            f"describes what GAAP requires of a public company like {n}?",
            ["Disclose consistently all positive AND negative financial information for each reporting period",
             "Disclose only positive news; bad news can wait until the next annual report",
             "Disclose whatever the CEO judges useful; GAAP is only for private companies",
             "Disclose revenue only; costs and debts are internal secrets"],
            "CED 3.3.A.4 / 3.9.B.2")


def mc_c3(P):  # 3.3 accounting dept vs finance dept
    return ("3.3", "accounting department vs finance department",
            "At the end of the quarter, one team **records and reports** what happened, and another team "
            "**analyzes the data and recommends strategy**. Which pairing is correct?",
            ["The accounting department records and reports; the finance department analyzes and recommends strategy",
             "The finance department records; the accounting department recommends strategy",
             "Both jobs belong to the marketing department",
             "The accounting department recommends strategy; external auditors do the recording"],
            "CED 3.3.B.1 / 3.3.B.4")


def mc_c4(P):  # 3.3 assets — built from the version's real balance sheet lines
    b = P["bs"]
    a = [f"Cash and cash equivalents ({m(b['cash'])})", f"Inventories ({m(b['inventory'])})",
         f"Property, plant and equipment ({m(b['ppne'])})"]
    wrong1 = [f"Cash and cash equivalents ({m(b['cash'])})", f"Accounts payable", f"Retained earnings"]
    wrong2 = [f"Inventories ({m(b['inventory'])})", f"Accounts receivable ({m(b['receivables'])})", f"Deferred revenue"]
    wrong3 = [f"Property, plant and equipment ({m(b['ppne'])})", f"Accounts payable", f"Short-term debt"]
    stem = (f"From {P['name'].split('(')[0].strip()}'s balance sheet in the Data Booklet, which list contains "
            "**only assets**?")
    return ("3.3", "assets vs liabilities vs equity", stem,
            ["; ".join(a) + "", "; ".join(wrong1), "; ".join(wrong2), "; ".join(wrong3)],
            "assets = items of value owned; payables/deferred revenue are liabilities; retained earnings is equity")


def mc_c5(P):  # 3.4 fixed vs variable
    return ("3.4", "fixed vs variable expenses",
            "A clothing factory doubles its output this year. Which list of costs will **stay the same in total** "
            "when output doubles?",
            ["Factory rent, insurance premiums, and base salaries of permanent staff",
             "Fabric, buttons, and packaging materials",
             "Piece-rate wages paid per garment sewn",
             "Shipping charges for each online order"],
            "CED 3.4.B.2 — fixed costs do not change with production levels")


def mc_c6(P):  # 3.4 one-time vs initial expenses
    return ("3.4", "one-time vs initial (start-up) expenses",
            "A new bubble-tea shop pays a lawyer to incorporate (one time), then pays rent and runs local "
            "advertising every month. Which classification is correct?",
            ["Incorporation legal fees are one-time start-up expenditures; rent and advertising are initial expenses that become ongoing operating costs",
             "All three are one-time start-up expenditures, because they happen in the first year",
             "Legal fees and rent are variable expenses; advertising is a fixed expense",
             "Rent is a one-time expenditure because the lease is signed only once"],
            "CED 3.4.A.2 / 3.4.A.3")


def mc_c7(P):  # 3.4 COGS vs cost of sales
    return ("3.4", "COGS vs cost of sales; direct vs indirect",
            "Which pairing of a business and its direct-cost label is correct?",
            ["A shoe manufacturer reports **cost of goods sold**; a consulting firm reports **cost of sales** (direct labor)",
             "A shoe manufacturer reports cost of sales; a consulting firm reports cost of goods sold",
             "Both report cost of goods sold, because both produce something",
             "Neither reports direct costs; all costs are indirect"],
            "CED 3.4.B.3 / 3.4.B.4")


def mc_c8(P):  # 3.5 loans vs equity
    return ("3.5", "loans vs equity financing",
            "A founder needs 2 million in funding to expand. Bank loan vs selling 25% of the shares to an "
            "investor — which statement is correct?",
            ["The loan must be repaid with interest (interest is a business expense); the investor becomes a part owner who shares future profits and losses",
             "The loan never has to be repaid if the business struggles; the investor must be repaid first",
             "Both are equity financing, because both supply cash",
             "The investor's money is a loan in disguise and must be repaid with 8% interest"],
            "CED 3.5.B.1")


def mc_c9(P):  # 3.5 bonds vs stock
    return ("3.5", "bonds vs stock",
            "An individual buys a **corporate bond** instead of **stock**. What did that person become?",
            ["A lender to the company, earning interest — not an owner",
             "An owner of the company, earning dividends",
             "A part owner who also must repay the company's debts",
             "A manager with voting rights on daily operations"],
            "CED 3.5.B.4")


def mc_c10(P):  # 3.5 secondary market
    return ("3.5", "secondary market",
            "What is the **secondary market**?",
            ["A market where previously issued loans, bonds and stock are resold among investors",
             "The first sale of new shares by the company itself",
             "A market only for bonds, where interest rates are set",
             "The company's own re-purchase of its shares from employees"],
            "CED 3.5.C.1")


def mc_c11(P):  # 3.9 fraud vs embezzlement vs transparency
    return ("3.9", "fraud vs embezzlement vs lack of transparency",
            "A controller inflates this quarter's revenue with fake contracts so the annual report looks "
            "stronger. A warehouse clerk later steals cash from the till. Which pairing is correct?",
            ["The controller committed **fraud** (misrepresenting financial data); the clerk committed **embezzlement** (stealing funds entrusted to them)",
             "The controller committed embezzlement; the clerk committed fraud",
             "Both are simply 'lack of transparency', which is legal if disclosed later",
             "Both are tax avoidance, which is legal"],
            "CED 3.9.A.1")


def mc_c12(P):  # 3.9 audit vs internal controls
    return ("3.9", "audit vs internal controls",
            "Which statement about **audits** and **internal controls** is correct?",
            ["An audit is an external review by an independent firm (public companies must have it annually); internal controls are the company's own ongoing processes to prevent error and fraud",
             "An audit is done daily by the company's own accountants; internal controls are done once a year by outsiders",
             "Public companies may skip independent audits if they have a code of conduct",
             "Internal controls are set by the SEC; audits are set by the marketing department"],
            "CED 3.9.B.2 / 3.9.B.4")


def mc_c13(P):  # 3.9.A.2 opportunity: access to large sums of cash
    return ("3.9", "access to business cash creates opportunity",
            "A shop keeps all weekend cash sales in an unlocked drawer that several employees can open, and "
            "the drawer is counted only at month-end. Which statement best applies the CED?",
            ["Unmonitored access to the business's cash gives people an opportunity to embezzle, misuse funds "
             "or falsify records for personal gain",
             "Cash-handling processes are only needed by businesses that accept credit cards",
             "As long as a cash drawer exists, no employee can be tempted to act unethically",
             "Access to cash only matters for public companies, because only they report to shareholders"],
            "CED 3.9.A.2")


def mc_c14(P):  # 3.9.A.3 incentives to misstate the financial position
    return ("3.9", "incentives to misstate financial position",
            "Why might a business or its financial managers portray the company's financial situation to "
            "stakeholders and to the government as better or worse than it really is?",
            ["To influence stock prices, secure better terms on loans, or avoid taxes",
             "Because GAAP applies only to private companies, not public ones",
             "Because professional ethics codes require managers to be as optimistic as possible",
             "Because external auditors ask companies to hide losses from investors"],
            "CED 3.9.A.3")


def mc_c15(P):  # 3.9.B.1 laws and punishments vary by country
    return ("3.9", "unethical practices are illegal in most countries",
            "Which statement about misuse of funds, tax evasion, embezzlement, bribery and fraud is correct?",
            ["They are illegal in most countries, but the laws and punishments vary from country to country",
             "They are legal everywhere as long as the company's board approves them",
             "Only fraud is illegal; the other practices are merely unprofessional",
             "They violate GAAP, but no country has laws against them"],
            "CED 3.9.B.1")


def mc_c16(P):  # 3.9.B.3 professional ethics codes
    return ("3.9", "professional ethics codes",
            "Professional organizations for accountants and financial managers maintain professional ethics "
            "codes for their members. Which set of values do those codes emphasize?",
            ["Honesty, integrity, transparency, objectivity, and confidentiality",
             "Profitability, growth, market share, and speed of reporting",
             "Secrecy, loyalty to the CEO, and aggressive tax planning",
             "Competition, advertising, and customer satisfaction"],
            "CED 3.9.B.3")


def mc_c17(P):  # 3.9.A.1 tax evasion vs tax avoidance
    return ("3.9", "tax evasion vs tax avoidance",
            "A business deliberately underreports its cash sales on its tax return so that it pays less tax "
            "than it legally owes. How should this be described?",
            ["Tax evasion — deliberately lying about income to reduce the tax owed, which is illegal",
             "Tax avoidance — using legal tax rules to reduce the tax owed",
             "Embezzlement — stealing money entrusted to the owner",
             "Lack of transparency — an ethical issue only, with no legal consequences"],
            "CED 3.9.A.1 / 3.9.B.1")


# ---- data items ------------------------------------------------------------


def mc_d1(P):  # 3.6 margin
    i = P["is"]
    if i.get("gross_profit") is not None and i.get("revenue"):
        correct = pc(i["gross_margin_pct"])
        cogs_ratio = round((i.get("cogs") or 0) / i["revenue"] * 100, 1) if i.get("revenue") else None
        opts = [correct, pc(i["net_margin_pct"]),
                pc(cogs_ratio) if cogs_ratio else pc((i["gross_margin_pct"] or 0) + 9.9),
                pc(round((i["gross_margin_pct"] or 0) + 6.5, 1))]
        stem = (f"From the income statement, {P['name'].split('(')[0].strip()}'s **gross margin** for {fy(P)} "
                f"(gross profit ÷ revenue) is closest to:")
        work = f"gross {m(i['gross_profit'])} ÷ revenue {m(i['revenue'])} = {pc(i['gross_margin_pct'])}"
        return ("3.6", "gross margin", stem, opts, work)
    # operating-margin variant (Delta / McDonald's / WeWork)
    correct = pc(i["op_margin_pct"])
    opts = [correct, pc(i["net_margin_pct"]),
            pc(round((i["op_margin_pct"] or 0) + 4.7, 1)),
            pc(round((i["op_margin_pct"] or 0) - 4.7, 1))]
    stem = (f"From the income statement, {P['name'].split('(')[0].strip()}'s **operating margin** for {fy(P)} "
            f"(operating income ÷ revenue) is closest to:")
    return ("3.6", "operating margin", stem, opts,
            f"operating income {m(i['operating_income'])} ÷ revenue {m(i['revenue'])} = {pc(i['op_margin_pct'])}")


def mc_d2(P):  # 3.6 revenue growth
    i = P["is"]
    g = i["rev_growth_pct"]
    prior = P["is_prior"]["revenue"]
    wrong_base = round((i["revenue"] - prior) / i["revenue"] * 100, 1)
    # The classic "wrong denominator" distractor (change ÷ NEW revenue) collapses onto
    # the correct answer when growth is tiny: for a 0.2% growth both round to 0.2%.
    # In that case use the "ratio, not growth" error instead, which is always distinct.
    if pc(wrong_base) == pc(g):
        wrong_base_txt = (f"{pc(round(i['revenue'] / prior * 100, 1))} — revenue this year as a "
                          "percentage of last year")
    else:
        wrong_base_txt = pc(wrong_base)
    opts = [pc(g), pc(i["ni_growth_pct"]), wrong_base_txt,
            f"{m(i['revenue'] - prior)} million (the dollar change)"]
    stem = (f"{P['name'].split('(')[0].strip()}'s revenue grew from {m(prior)} ({fy_prior(P)}) "
            f"to {m(i['revenue'])} ({fy(P)}). The **percentage growth** is closest to:")
    return ("3.6", "percentage change (revenue growth)", stem, opts,
            f"({m(i['revenue'])} − {m(prior)}) ÷ {m(prior)} = {pc(g)}")


def mc_d3(P):  # 3.6 ladder reading
    i = P["is"]
    stem = (f"On {P['name'].split('(')[0].strip()}'s income statement, which line reports the result "
            f"**for the whole year after all costs, interest and taxes**?")
    opts = [f"Net income — {m(i['net_income'])}",
            f"Operating income — {m(i['operating_income'])}",
            f"Gross profit — {m(i.get('gross_profit'))}" if i.get("gross_profit") else f"Pre-tax income — {m(i['pretax'])}",
            f"Revenue — {m(i['revenue'])}"]
    return ("3.6", "income statement ladder", stem, opts,
            f"the ladder ends at net income {m(i['net_income'])}")


def mc_d4(P):  # 3.6 net margin
    i = P["is"]
    nm = i["net_margin_pct"]
    opts = [pc(nm), pc(i.get("gross_margin_pct") or (i.get("op_margin_pct") or 0) + 6.2),
            pc(round(nm * 10, 1) if abs(nm) < 10 else round(nm / 10, 1)),
            pc(round(nm + 5.0, 1))]
    stem = (f"{P['name'].split('(')[0].strip()}'s **net profit margin** for {fy(P)} (net income ÷ revenue) "
            f"is closest to:")
    return ("3.6", "net profit margin", stem, opts,
            f"{m(i['net_income'])} ÷ {m(i['revenue'])} = {pc(nm)}")


def mc_d5(P):  # 3.4/3.6 opex reading
    i = P["is"]
    if i.get("opex") is not None:
        stem = (f"{P['name'].split('(')[0].strip()}'s **total operating expenses** (indirect costs of running "
                f"the business, as opposed to cost of sales) for {fy(P)} were:")
        opts = [m(i["opex"]), m(i.get("cogs")) if i.get("cogs") else m(i["revenue"] * 0.42),
                m(i["operating_income"]), m(i["revenue"])]
        return ("3.4", "operating expenses vs COGS", stem, opts,
                f"total operating expenses {m(i['opex'])} (COGS {m(i.get('cogs'))} sits above them)")
    if i.get("sa_expense") is not None:
        se = i["sa_expense"]
        stem = (f"{P['name'].split('(')[0].strip()}'s **operating, selling, general and administrative "
                f"expenses** — indirect costs of running the business, reported **below** cost of sales — "
                f"for {fy(P)} were:")
        opts = [m(se), m(i.get("cogs")), m(i["operating_income"]), m(i["revenue"])]
        return ("3.4", "operating expenses vs COGS", stem, opts, f"operating, S&GA expenses {m(se)}")
    # A-share variant: selling expenses
    se = i["selling_expense"]
    stem = (f"{P['name'].split('(')[0].strip()}'s **selling expenses** for {fy(P)} — an operating "
            f"expense, not cost of sales — were:")
    opts = [m(se), m(i.get("cogs")), m(i["operating_income"]), m(i["revenue"])]
    return ("3.4", "operating expenses vs COGS", stem, opts, f"selling expenses {m(se)}")


def mc_d6(P):  # 3.7 working capital
    b = P["bs"]
    wc = b["working_capital"]
    opts = [m(wc), m(b["total_current_assets"] + b["total_current_liabilities"]),
            m(P["bs_prior"]["working_capital"]),
            m(b["total_current_assets"] - b["total_liabilities"])]
    stem = (f"At {P['date_bs']}, {P['name'].split('(')[0].strip()}'s **working capital** "
            f"(total current assets − total current liabilities) was:")
    return ("3.7", "working capital", stem, opts,
            f"{m(b['total_current_assets'])} − {m(b['total_current_liabilities'])} = {m(wc)}")


def mc_d7(P):  # 3.7 A = L + E
    b = P["bs"]
    A, L, E = b["total_assets"], b["total_liabilities"], b["total_equity"]
    pb = P["bs_prior"]
    stem = (f"Which computation correctly **verifies the balance sheet equation** for "
            f"{P['name'].split('(')[0].strip()} at {P['date_bs']} (all in {u(P)})?")
    opts = [f"Total liabilities {m(L)} + owners' equity {m(E)} = total assets {m(A)}",
            f"Total liabilities {m(pb['total_liabilities'])} + owners' equity {m(E)} = total assets {m(A)}",
            f"Total assets {m(A)} − owners' equity {m(E)} = total current liabilities {m(b['total_current_liabilities'])}",
            f"Total assets {m(A)} + total liabilities {m(L)} = owners' equity {m(A + L)}"]
    work = f"{m(L)} + {m(E)} = {m(A)} = total assets ✓"
    return ("3.7", "A = L + OE checking mechanism", stem, opts, work)


def mc_d8(P):  # 3.7 working-capital sufficiency: current ratio (teacher-approved extension)
    b = P["bs"]
    cr = b["current_ratio"]
    prior = P["bs_prior"]["current_ratio"]
    d2 = prior if (prior is not None and abs(prior - cr) >= 0.15) else round(cr + 0.37, 2)
    opts = [f"{cr:.2f}", f"{(1 / cr):.2f}" if cr else "—", f"{d2:.2f}",
            m(b["working_capital"])]
    stem = (f"{P['name'].split('(')[0].strip()}'s **current ratio** at {P['date_bs']} "
            f"(total current assets ÷ total current liabilities) is:")
    return ("3.7", "current ratio (working-capital sufficiency)", stem, opts,
            f"{m(b['total_current_assets'])} ÷ {m(b['total_current_liabilities'])} = {cr:.2f}")


def mc_d9(P):  # 3.7 equity = A − L
    b = P["bs"]
    A, L, E = b["total_assets"], b["total_liabilities"], b["total_equity"]
    opts = [m(E), m(A + L), m(A), m(L - A)]
    neg = " (negative — liabilities exceed assets)" if E < 0 else ""
    stem = (f"{P['name'].split('(')[0].strip()}'s **owners' equity (net worth of the business)** at "
            f"{P['date_bs']}{neg} equals:")
    return ("3.7", "owners' equity = assets − liabilities", stem, opts,
            f"{m(A)} − {m(L)} = {m(E)}")


def mc_d10(P):  # 3.8 financing section
    c = P["cf"]
    name = P["name"].split("(")[0].strip()
    stem = (f"Dividends paid, debt repayments and money borrowed are all reported in the same section of "
            f"{name}'s cash flow statement. That section — and {name}'s net cash flow there for {fy(P)} — is:")
    opts = [f"Financing activities; {m(c['fin_cf'])}",
            f"Operating activities; {m(c['op_cf'])}",
            f"Investing activities; {m(c['inv_cf'])}",
            f"Financing activities; {m(c['net_change'])}"]
    return ("3.8", "financing activities section", stem, opts,
            f"net financing cash flow {m(c['fin_cf'])}")


def mc_d11(P):  # 3.8 net change in cash
    c = P["cf"]
    opts = [m(c["net_change"]), m(c["op_cf"]), m(c["op_cf"] + c["inv_cf"]),
            m(c["end_cash"])]
    stem = (f"{P['name'].split('(')[0].strip()}'s cash flow statement for {fy(P)}: the **net increase/(decrease) "
            f"in cash** (operating + investing + financing, plus any FX effect shown on the statement) was:")
    return ("3.8", "net change in cash = O + I + F + FX", stem, opts,
            f"{m(c['op_cf'])} + {m(c['inv_cf'])} + {m(c['fin_cf'])} + FX "
            f"{m(c['fx']) if c['fx'] is not None else '0 (no FX line on the statement)'} = {m(c['net_change'])}")


def mc_d12(P):  # 3.8 capex section
    c = P["cf"]
    stem = (f"{P['name'].split('(')[0].strip()} bought new property, plant and equipment (capital expenditures) "
            f"during {fy(P)}. On the cash flow statement this appears as:")
    opts = [f"An investing-activities OUTFLOW of {m(c['capex'])}",
            f"An operating-activities OUTFLOW of {m(c['capex'])}",
            f"A financing-activities INFLOW of {m(abs(c['capex']))}" if c["capex"] else "—",
            f"An investing-activities INFLOW of {m(abs(c['capex']))}"]
    return ("3.8", "investing activities = capex", stem, opts,
            f"capex {m(c['capex'])} is an investing outflow")


def mc_d13(P, idx):  # 3.5 annual rate of return (seeded scenario)
    P0 = 80 + 4 * idx
    div = 2.0 + 0.5 * idx
    S = round(P0 * (1.06 + 0.005 * idx), 2)
    r = (div + S - P0) / P0 * 100
    opts = [f"{r:.1f}%", f"{div / P0 * 100:.1f}%", f"{(S - P0) / S * 100:.1f}%",
            f"{(div + S - P0) / S * 100:.1f}%"]
    stem = (f"An investor bought one share of {P['name'].split('(')[0].strip()} stock a year ago at "
            f"**{cur(P)} {P0:.2f}**, collected a **{cur(P)} {div:.2f}** dividend, and sells today at "
            f"**{cur(P)} {S:.2f}**. The **annual rate of return** — (dividend + capital gain) ÷ purchase "
            f"price — is:")
    return ("3.5", "annual rate of return", stem, opts,
            f"({div:.2f} + {S - P0:.2f}) ÷ {P0:.2f} = {r:.2f}% → {r:.1f}%")


MC_BUILDERS = [mc_c1, mc_c2, mc_c3, mc_c4, mc_c5, mc_c6, mc_c7, mc_c8, mc_c9, mc_c10,
               mc_d1, mc_d2, mc_d3, mc_d4, mc_d5, mc_d6, mc_d7, mc_d8, mc_d9, mc_d10,
               mc_d11, mc_d12,
               mc_c11, mc_c12, mc_c13, mc_c14, mc_c15, mc_c16, mc_c17,   # 3.9 × 7（仅选择题）
               None]  # None → mc_d13 (needs idx)


# ---------------------------------------------------------------- SA items


def sa1(P):
    """3.6 income statement ladder (10)."""
    i, ip = P["is"], P["is_prior"]
    name = P["name"].split("(")[0].strip()
    if i.get("gross_profit") is not None:
        stem = (f"**S1. The income statement (10 points).** Use {name}'s income statement in the Data Booklet.\n\n"
                f"(a) Compute **gross profit** for {fy(P)} (revenue − cost of sales) and the **gross margin** "
                f"(gross profit ÷ revenue). (3)\n\n"
                f"(b) Compute the **gross margin for {fy_prior(P)}** and state whether it rose or fell. (2)\n\n"
                f"(c) Name the **one expense or income line below gross profit** that moved by the largest amount "
                f"between the two years, and give its two values. (2)\n\n"
                f"(d) In one or two sentences: why did **net income** "
                f"{'grow' if (i['ni_growth_pct'] or 0) >= 0 else 'fall'} "
                f"{pc(abs(i['ni_growth_pct'] or 0))} while revenue grew {pc(i['rev_growth_pct'])}? "
                f"Support it with one line from the statement. (3)")
        # biggest mover below gross profit
        cand = []
        for k in ("opex",):
            if i.get(k) and ip.get(k):
                cand.append(("Total operating expenses", i[k] - ip[k]))
        key = P["cf"]["dna"]  # not on IS; use pretax−opinc gap lines generically
        ip_gm = round(ip["gross_profit"] / ip["revenue"] * 100, 1) if ip.get("gross_profit") and ip.get("revenue") else None
        work = (f"(a) {m(i['revenue'])} − {m(i['cogs'])} = {m(i['gross_profit'])}; "
                f"{pc(i['gross_margin_pct'])}\n"
                f"(b) {pc(ip_gm)} → {'rose' if (i['gross_margin_pct'] or 0) > (ip_gm or 0) else 'fell'}\n"
                f"(d) net income {m(i['net_income'])} vs {m(ip['net_income'])}; "
                f"revenue {m(i['revenue'])} vs {m(ip['revenue'])}; see the largest swings between "
                f"operating income {m(i['operating_income'])} vs {m(ip['operating_income'])} and tax "
                f"{m(i['tax'])} vs {m(ip['tax'])}")
        return {"id": "S1", "topic": "3.6", "stem": stem, "work": work, "rules": 8,
                "rubric": "(a) 3 = 1 correct subtraction + 1 correct division + 1 unit/percent form; "
                          "(b) 2 = 1 value + 1 direction; (c) 2 = 1 line + 1 values; (d) 3 = 1 claim + 1 line cited + 1 arithmetic tie-in."}
    # no-gross variant (Delta / McDonald's / WeWork)
    stem = (f"**S1. The income statement (10 points).** Use {name}'s income statement in the Data Booklet.\n\n"
            f"(a) Compute the **operating margin** (operating income ÷ revenue) for {fy(P)} and for "
            f"{fy_prior(P)}. (4)\n\n"
            f"(b) Compute the **revenue growth rate** between the two years. (2)\n\n"
            f"(c) Name the **one cost line** that grew (or fell) by the largest amount, with both values. (2)\n\n"
            f"(d) In one sentence: what does the margin change say about how costs moved relative to revenue? (2)")
    work = (f"(a) {m(i['operating_income'])} ÷ {m(i['revenue'])} = {pc(i['op_margin_pct'])}; "
            f"{m(ip['operating_income'])} ÷ {m(ip['revenue'])} = "
            f"{pc(round(ip['operating_income'] / ip['revenue'] * 100, 1))}\n"
            f"(b) ({m(i['revenue'])} − {m(ip['revenue'])}) ÷ {m(ip['revenue'])} = {pc(i['rev_growth_pct'])}\n"
            f"(d) margin {pc(i['op_margin_pct'])} vs {pc(round(ip['operating_income'] / ip['revenue'] * 100, 1))}")
    return {"id": "S1", "topic": "3.6", "stem": stem, "work": work, "rules": 7,
            "rubric": "(a) 4 = 1+1 values + 1+1 divisions; (b) 2; (c) 2; (d) 2 = 1 claim + 1 reason."}


def sa2(P):
    """3.7 balance sheet equation + working capital (10)."""
    b, bp = P["bs"], P["bs_prior"]
    name = P["name"].split("(")[0].strip()
    neg = (" Note: equity is NEGATIVE for this company — the model answer explains what that means."
           if b["total_equity"] < 0 else "")
    stem = (f"**S2. The balance sheet (10 points).** Use {name}'s balance sheet in the Data Booklet.{neg}\n\n"
            f"(a) Verify the balance sheet equation **A = L + OE** at {P['date_bs']} using the actual numbers. (3)\n\n"
            f"(b) Compute **working capital** (total current assets − total current liabilities) at both dates. (3)\n\n"
            f"(c) Compute the **current ratio** (total current assets ÷ total current liabilities) at "
            f"{P['date_bs']}. (1)\n\n"
            f"(d) In one or two sentences: what do your working-capital and current-ratio numbers tell a "
            f"**lender** about {name}'s ability to pay its short-term bills? Use your numbers. (3)")
    work = (f"(a) {m(b['total_liabilities'])} + {m(b['total_equity'])} = {m(b['total_liabilities'] + b['total_equity'])} "
            f"= total assets {m(b['total_assets'])} ✓\n"
            f"(b) {m(b['total_current_assets'])} − {m(b['total_current_liabilities'])} = {m(b['working_capital'])}; "
            f"{m(bp['total_current_assets'])} − {m(bp['total_current_liabilities'])} = {m(bp['working_capital'])}\n"
            f"(c) {m(b['total_current_assets'])} ÷ {m(b['total_current_liabilities'])} = {b['current_ratio']:.2f}")
    extra = ""
    if b["total_equity"] < 0:
        extra = ("\nModel answer note: equity is negative — cumulative losses/treasury buybacks exceed paid-in "
                 "capital; creditors' claims exceed owners' claims. The company survives on cash flow and "
                 "refinancing, which is exactly the risk a lender probes.")
    return {"id": "S2", "topic": "3.7", "stem": stem, "work": work + extra, "rules": 8,
            "rubric": "(a) 3 = 1 L + 1 E + 1 sum equals assets; (b) 3 = 1.5 + 1.5; (c) 1; "
                      "(d) 3 = 1 uses own numbers + 1 short-term-payment point + 1 conclusion (cover/insufficient)."}
    # (return dict above; unreachable)


def sa3(P):
    """3.8 cash flow statement (10)."""
    c = P["cf"]
    name = P["name"].split("(")[0].strip()
    if P.get("currency") == "CNY":
        stem = (f"**S3. The cash flow statement (10 points).** Use {name}'s cash flow statement in the Data "
                f"Booklet.\n\n"
                f"(a) Report the three net cash flows for {fy(P)}: **operating**, **investing**, **financing**. (3)\n\n"
                f"(b) Show that operating + investing + financing (plus the FX effect) equals the **net increase/"
                f"(decrease) in cash**. (2)\n\n"
                f"(c) Cash received from customers ({m(c['cash_from_customers'])}) is LARGER than operating revenue "
                f"({m(P['is']['revenue'])}). Give **two reasons** why cash receipts can exceed revenue in the same "
                f"year. (3)\n\n"
                f"(d) In one sentence: what does it mean when investing cash flow is negative year after year? (2)")
        work = (f"(a) O {m(c['op_cf'])}; I {m(c['inv_cf'])}; F {m(c['fin_cf'])}\n"
                f"(b) {m(c['op_cf'])} + {m(c['inv_cf'])} + {m(c['fin_cf'])} + FX {m(c['fx'])} = {m(c['net_change'])} ✓\n"
                f"(c) model answers: VAT collected on top of revenue; collecting last year's receivables; "
                f"advance payments/contract liabilities collected before delivery\n"
                f"(d) negative investing CF = the company is still buying/building long-term assets (expanding); "
                f"for Haitian also heavy purchases of financial investments")
        return {"id": "S3", "topic": "3.8", "stem": stem, "work": work, "rules": 7,
                "rubric": "(a) 3 = 1 each; (b) 2 = 1 arithmetic + 1 match to printed line; "
                          "(c) 3 = 1.5 per valid reason (VAT, receivables collected, advances); "
                          "(d) 2 = 1 claim + 1 reason."}
    stem = (f"**S3. The cash flow statement (10 points).** Use {name}'s cash flow statement in the Data Booklet.\n\n"
            f"(a) Report the three net cash flows for {fy(P)}: **operating**, **investing**, **financing**. (3)\n\n"
            f"(b) Show that operating + investing + financing (plus any FX effect shown on the statement) "
            f"equals the **net increase/(decrease) in cash**, and that the beginning balance plus that change "
            f"equals the ending balance. (2)\n\n"
            f"(c) Net income was {m(c['cf_net_income'])} but operating cash flow was {m(c['op_cf'])}. Name **two "
            f"lines from the statement** that explain part of the difference, with their values. (3)\n\n"
            f"(d) In one sentence: why can a profitable company still run out of cash? (2)")
    n1 = c["top_noncash"][0] if c["top_noncash"] else ("Depreciation and amortization", c["dna"])
    n2 = (c["top_noncash"][1] if len(c["top_noncash"]) > 1 else (c["top_wc"][0] if c["top_wc"] else ("working-capital changes", None)))
    w1 = c["top_wc"][0] if c["top_wc"] else None
    work = (f"(a) O {m(c['op_cf'])}; I {m(c['inv_cf'])}; F {m(c['fin_cf'])}\n"
            f"(b) {m(c['op_cf'])} + {m(c['inv_cf'])} + {m(c['fin_cf'])} + FX {m(c['fx'] or 0)} = {m(c['net_change'])}; "
            f"{m(c['beg_cash'])} + {m(c['net_change'])} = {m(c['end_cash'])} ✓\n"
            f"(c) acceptable: non-cash add-backs — {n1[0]} {m(n1[1])}, {n2[0]} {m(n2[1])}; working-capital moves — "
            f"{(w1[0] + ' ' + m(w1[1])) if w1 else 'see statement'}\n"
            f"(d) accrual profit ≠ cash; obligations (payroll, suppliers, debt) fall due before revenue arrives")
    return {"id": "S3", "topic": "3.8", "stem": stem, "work": work, "rules": 7,
            "rubric": "(a) 3 = 1 each; (b) 2 = 1 footing + 1 roll-forward; (c) 3 = 1.5 per cited line with value; "
                      "(d) 2 = 1 claim + 1 reason."}


def sa4(P, idx):
    """3.4 + 3.5 cost classification + break-even (10), seeded per version."""
    P0 = 12.0 + idx            # price per cup
    vc = round(P0 * 0.4, 2)    # variable cost per cup
    be = 9000 + 500 * idx      # target break-even units
    fc = round(be * (P0 - vc), 0)   # fixed costs implied
    fc10 = round(fc * 1.10, 0)
    stem = (f"**S4. Costs and break-even (10 points).** A café chain is planning a new drink bar:\n\n"
            f"- Selling price **{cur(P)} {P0:.2f}** per cup; variable cost **{cur(P)} {vc:.2f}** per cup "
            f"(milk, cup, syrup); fixed costs **{cur(P)} {m(fc)}** per year (rent, base salaries, insurance).\n\n"
            f"(a) Classify each of the six costs below as **fixed or variable**, and as **direct or indirect** "
            f"to the drink bar. (3)\n\n"
            f"(i) Milk and cups (ii) Rent of the bar (iii) Manager's salary (paid regardless of sales) "
            f"(iv) Syrup per cup (v) Head-office accounting fees (vi) Hourly barista wages per cup served\n\n"
            f"(b) Compute the **break-even number of cups** for the year. (4)\n\n"
            f"(c) The landlord raises rent by 10% (fixed costs become {cur(P)} {m(fc10)}). Compute the new "
            f"break-even. (2)\n\n"
            f"(d) In one sentence: why should the owner compute break-even **before** borrowing to open the bar? (1)")
    cm = P0 - vc
    work = (f"(a) milk/cups = variable + direct; rent = fixed + indirect; manager salary = fixed + indirect; "
            f"syrup = variable + direct; accounting fees = fixed + indirect; hourly barista wages = variable + direct\n"
            f"(b) contribution per cup = {P0:.2f} − {vc:.2f} = {cm:.2f}; break-even = {m(fc)} ÷ {cm:.2f} "
            f"= {be:,.0f} cups\n(c) {m(fc10)} ÷ {cm:.2f} = {fc10 / cm:,.0f} cups\n"
            f"(d) break-even shows the sales the bar must reach before interest and principal can be repaid")
    return {"id": "S4", "topic": "3.4+3.5", "stem": stem, "work": work, "rules": 8,
            "rubric": "(a) 3 = 0.25 per correct cell (6 costs × fixed/variable + direct/indirect = 12 cells); "
                      f"(b) 4 = 1 formula + 1 contribution + 1 division + 1 answer {be:,}; "
                      f"(c) 2 = 1 method + 1 answer {fc10 / cm:,.0f}; (d) 1."}


def sa5(P, idx):
    """3.9 ethics & financial reporting (10), scenario rotated per version."""
    scenarios = [
        dict(title="falsified revenue",
             body=("Quarter-end is near and the division will miss its target. The division controller posts "
                   "sales for goods that have NOT been shipped, and the annual report shows revenue that was "
                   "never earned."),
             practice="falsifying financial statements — FRAUD",
             why=("GAAP requires consistent disclosure of all positive and negative information each period; "
                  "recording unearned revenue misrepresents performance and misleads shareholders, investors "
                  "and lenders who rely on the statements"),
             neighbor="Embezzlement is STEALING funds you have access to; nothing is stolen here — records are lied about. Fraud = deception; embezzlement = theft.",
             control="an independent external audit (required annually for public companies) — auditors test revenue against shipping documents; plus the company's code of conduct"),
        dict(title="the till is short",
             body=("A store cashier has been pocketing cash from weekend sales for months. The books balance "
                   "because the cashier also writes fake 'discounts' into the register log."),
             practice="EMBEZZLEMENT — stealing money entrusted to you (with records falsified to hide it)",
             why=("the company's owners and lenders are deprived of assets; the financial statements no longer "
                  "report the true cash position, which violates GAAP's full and honest disclosure"),
             neighbor="The falsified register entries edge toward fraud; the core act is embezzlement — theft by someone entrusted with funds. Fraud = misrepresenting data; embezzlement = stealing.",
             control="cash-handling processes: separation of duties (one person logs, another counts), daily till reconciliation, surprise counts; backed by the code of conduct"),
        dict(title="the hidden loan",
             body=("To keep the year-end report clean, management parks a large loan in an affiliate company's "
                   "books so it never appears on the company's own balance sheet, and tells investors the debt "
                   "is lower than it is."),
             practice="lack of transparency → FRAUD (misleading disclosure)",
             why=("GAAP and financial-market regulations exist so investors get accurate information; hiding "
                  "debt misleads lenders and shareholders and inflates the apparent net worth"),
             neighbor="No cash was stolen — this is misrepresentation by omission and statement, i.e. fraud/lack of transparency, not embezzlement (theft).",
             control="independent audit confirming the balance sheet against debt confirmations from banks; disclosure committee; code of conduct with whistleblower channel"),
        dict(title="the supplier kickback",
             body=("A purchasing manager takes a personal payment from a supplier in exchange for signing a "
                   "supply contract at inflated prices."),
             practice="BRIBERY (and misuse of the company's funds through overpayment)",
             why=("it corrupts the company's spending decisions; the inflated costs flow into COGS/operating "
                  "expenses and misstate profit, breaking GAAP's honest reporting"),
             neighbor="No one altered the statements directly — the dishonesty is in the procurement decision. It is bribery (offering/taking value to influence a decision), not fraud on the statements.",
             control="codes of conduct + procurement controls: competitive bids, approval limits, audit of supplier contracts"),
    ]
    sc = scenarios[idx % len(scenarios)]
    stem = (f"**S5. Ethics and financial reporting (10 points).** Read the scenario.\n\n"
            f"> {sc['body']}\n\n"
            f"(a) Name the unethical/illegal practice shown, using the correct term. (3)\n\n"
            f"(b) Explain in one or two sentences why the practice breaks the rules of honest financial "
            f"reporting (GAAP / transparency) and say **who is harmed**. (2)\n\n"
            f"(c) Distinguish this practice from its nearest neighbour (e.g., fraud vs embezzlement). (2)\n\n"
            f"(d) Name **one specific control** that would prevent or detect it, and say whether it is an "
            f"internal mechanism or an external requirement. (3)")
    work = (f"(a) {sc['practice']}\n(b) {sc['why']}\n(c) {sc['neighbor']}\n(d) {sc['control']}")
    return {"id": "S5", "topic": "3.9", "stem": stem, "work": work, "rules": 0,
            "rubric": "(a) 3 = correct CED term (fraud / embezzlement / bribery / misuse of funds / lack of "
                      "transparency); (b) 2 = 1 GAAP/transparency point + 1 harmed party; (c) 2 = correct "
                      "contrast; (d) 3 = 1 named control + 1 internal/external + 1 why it works."}


# ---------------------------------------------------------------- booklet


def fmt_row(label, values):
    vals = [m(v) if isinstance(v, (int, float)) else (v or "") for v in values]
    return f"| {label} | " + " | ".join(vals) + " |"


def clean_stmt_rows(rows, ncols=2):
    """(label, v1, v2) rows from an R-file parse, dropping noise."""
    out = []
    for r in rows:
        lab = re.sub(r"\s+", " ", (r[0] or "")).strip()
        if not lab or len(lab) > 88:
            continue
        if re.match(r"^(earnings per share|shares used|basic|diluted|weighted-average)", lab, re.I):
            continue
        vals = []
        for j in range(1, ncols + 1):
            raw = (r[j] if j < len(r) else "").strip()
            v = None
            if raw:
                s = raw.replace(",", "").replace("$", "").strip()
                neg = s.startswith("(") and s.endswith(")")
                s2 = s.strip("()").replace("—", "")
                if s2 and re.match(r"^[\d.]+$", s2):
                    v = float(s2) * (-1 if neg else 1)
            vals.append(v)
        if all(v is None for v in vals):
            continue  # section headers carry their label only
        out.append((lab, vals))
    return out


def booklet_md(pack, raw=None):
    """Markdown for the data booklet (two years, as reported)."""
    cur_u = "CNY million" if pack.get("currency") == "CNY" else "US$ million"
    title = f"{pack['name']} — Data Booklet"
    lines = [f"# DATA BOOKLET — {title}", "",
             f"*All figures as reported, in {cur_u}. Two most recent periods.*", ""]
    if pack.get("cn_note"):
        lines += [f"*{pack['cn_note']}*", ""]
    if pack.get("currency") == "CNY":
        books = pack["booklet"]
        specs = [
            ("CONSOLIDATED INCOME STATEMENT", books["is"],
             pack["date_is"] + " · prior: " + pack["date_is_prior"]),
            ("CONSOLIDATED BALANCE SHEET", books["bs"],
             pack["date_bs"] + " · prior: " + pack["date_bs_prior"]),
            ("CONSOLIDATED STATEMENT OF CASH FLOWS", books["cf"], "FY2025 · prior: FY2024"),
        ]
        for title_s, rows, dates in specs:
            lines += [f"## {title_s}", f"*{dates}*", "",
                      "| Item | " + fy(pack) + " | " + fy_prior(pack) + " |",
                      "|---|---|---|"]
            for row in rows:
                lines.append(fmt_row(row["label"], row["v"]))
            lines.append("")
    else:
        assert raw is not None
        stmts = raw["statements"]
        if any(b.get("_liab_derived") for b in (pack["bs"], pack["bs_prior"])):
            lines += ["> This company prints liability **group totals** (current / non-current) but no single "
                      "\"Total liabilities\" line: total liabilities = current + non-current. Verify the "
                      "balance sheet equation by adding the two groups.", ""]
        specs = [
            ("INCOME STATEMENT", "is", pack["date_is"] + " · prior: " + pack["date_is_prior"]),
            ("BALANCE SHEET", "bs", pack["date_bs"] + " · prior: " + pack["date_bs_prior"]),
            ("STATEMENT OF CASH FLOWS", "cf", fy(pack) + " · prior: " + fy_prior(pack)),
        ]
        for title_s, kind, dates in specs:
            s = stmts[kind]
            lines += [f"## {title_s} — {s['short']}", f"*{dates}*", "",
                      "| Item | " + fy(pack) + " | " + fy_prior(pack) + " |",
                      "|---|---|---|"]
            for lab, vals in clean_stmt_rows(s["rows"], 2):
                lines.append(fmt_row(lab, vals))
            lines.append("")
    lines += [f"*Source: {pack['source']} (accession {pack['accn']}). "
              f"Figures verified against the filing; balance sheet equation and cash-flow footing checked.*", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------- paper assembly

LETTERS = "ABCD"


def shuffled_options(opts, rng):
    perm = list(range(4))
    rng.shuffle(perm)
    texts = [opts[i] for i in perm]
    letter_of_orig = {i: LETTERS[pos] for pos, i in enumerate(perm)}
    correct_letter = letter_of_orig[0]
    return texts, correct_letter


PCT_RE = re.compile(r"^[−\-]?\d[\d,]*\.\d%$")
NUM_RE = re.compile(r"^\(?[\d,]+(\.\d)?\)?$")


def _as_pct(t):
    s = t.replace("−", "-").replace(",", "").rstrip("%")
    try:
        return float(s)
    except ValueError:
        return None


def _as_num(t):
    s = t.replace(",", "").strip()
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()").replace("—", "")
    if not s:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return -v if neg else v


def distinctify(opts):
    """Push numeric options apart so no two choices are within a confusable distance."""
    out = list(opts)
    for _ in range(6):
        changed = False
        for a in range(len(out)):
            for b in range(len(out)):
                if a == b:
                    continue
                if PCT_RE.match(out[a]) and PCT_RE.match(out[b]):
                    va, vb = _as_pct(out[a]), _as_pct(out[b])
                    if va is not None and vb is not None and abs(va - vb) < 0.5 and b != 0:
                        out[b] = pc(round(vb + 3.3 if vb < va else vb - 3.3, 1))
                        changed = True
                elif NUM_RE.match(out[a]) and NUM_RE.match(out[b]):
                    va, vb = _as_num(out[a]), _as_num(out[b])
                    if va is not None and vb is not None and abs(va - vb) < 1.0 and b != 0:
                        nv = vb * 1.21 + 7 if vb >= 0 else vb * 1.21 - 7
                        out[b] = m(nv)
                        changed = True
        if not changed:
            break
    return out


def build_version(vletter, key, short, packs, raws, seed_base):
    pack = packs[key]
    idx = seed_base
    rng_seed = seed_base * 1000 + 7
    import random
    rng = random.Random(rng_seed)

    mc = []
    for bi, builder in enumerate(MC_BUILDERS):
        if builder is None:
            item = mc_d13(pack, idx)
        else:
            item = builder(pack)
        topic, concept, stem, opts, work = item
        # de-duplicate option texts (fallback: nudge by letter)
        seen, final = set(), []
        for o in opts:
            o2 = o
            k = 0
            while o2 in seen and k < 4:
                k += 1
                o2 = o + f"  (variant {k})"
            seen.add(o2)
            final.append(o2)
        final = distinctify(final)
        # Guard: a student paper must never ship with two options carrying the same
        # value (that makes the item unanswerable) nor with a visible de-dup label.
        base = [re.sub(r"\s*\(variant \d+\)\s*$", "", o).strip() for o in final]
        if len(set(base)) != len(base):
            raise SystemExit(f"Version {vletter}: duplicated option value in "
                             f"{topic!r}: {base}")
        if any("(variant" in o for o in final):
            raise SystemExit(f"Version {vletter}: de-dup label left in {topic!r}: {final}")
        texts, ans = shuffled_options(final, rng)
        mc.append({"no": len(mc) + 1, "topic": topic, "concept": concept,
                   "stem": stem, "opts": texts, "ans": ans, "work": work})

    sas = [sa1(pack), sa2(pack), sa3(pack), sa4(pack, idx)]

    # ---------------- student paper
    L = []
    L.append(f"# Unit 3 Final Exam — Version {vletter} ({short})")
    L.append("")
    L.append("**AP Business with Personal Finance · Unit 3 (CED 3.3–3.9) · 100 points · 90 minutes**")
    L.append("")
    L.append("**Name: ______________________ Class: __________ Date: __________**")
    L.append("")
    L.append("## Instructions")
    L.append("")
    L.append(f"- **Time:** 90 minutes total — about **15 minutes** to read the Data Booklet (last pages) and "
             f"this page, **75 minutes** to answer.")
    L.append("- **Section A — Multiple choice, 30 questions × 2 points = 60 points.** Choose the ONE best "
             "answer and fill the circle ◯ before that option completely (◯ → ●). More than one circle "
             "filled in for a question = 0 for that question.")
    L.append("- **Section B — Short answer, 4 questions × 10 points = 40 points.** Write in the spaces "
             "provided. **Show your calculations** — a correct number with no working earns half credit; a "
             "concept named with no evidence earns no credit.")
    L.append("- All statement data is real, taken from the company's annual filing; the Data Booklet is the "
             f"only data source you need. All amounts are in **{u(P := pack)}s** unless a question says otherwise.")
    L.append("- You may use a silent, non-programmable calculator. No phones or other devices.")
    L.append("")
    L.append('<div class="page-break"></div>')
    L.append("")
    L.append("# SECTION A — MULTIPLE CHOICE (30 × 2 = 60 points)")
    L.append("")
    for q in mc:
        L.append(f"**Q{q['no']}.** {q['stem']}")
        L.append("")
        for li, t in enumerate(q["opts"]):
            L.append(f"◯ {LETTERS[li]}. {t}")
            L.append("")
        L.append("")
    L.append('<div class="page-break"></div>')
    L.append("")
    L.append("# SECTION B — SHORT ANSWER (4 × 10 = 40 points)")
    L.append("")
    for s in sas:
        L.append(s["stem"])
        L.append("")
        L.append("```answer2x")
        for _ in range(s["rules"]):
            L.append("_")
        L.append("```")
        L.append("")
    L.append('<div class="page-break"></div>')
    L.append("")
    L.append(booklet_md(pack, raws.get(key)))
    student_md = "\n".join(L)

    # ---------------- teacher key
    K = []
    K.append(f"# Unit 3 Final Exam — Answer Key (Version {vletter} · {short})")
    K.append("")
    K.append(f"**{pack['name']} · {pack['accn']} · filed {pack['filed']}**")
    K.append("")
    K.append("## Section A answers")
    K.append("")
    K.append("| Q | Answer | Topic | Focus | Working |")
    K.append("|---|---|---|---|---|")
    for q in mc:
        K.append(f"| Q{q['no']} | **{q['ans']}** | {q['topic']} | {q['concept']} | {q['work']} |")
    K.append("")
    K.append("## Section B model answers & rubrics")
    K.append("")
    for s in sas:
        K.append(f"### {s['id']} ({s['topic']})")
        K.append("")
        K.append("**Model answer / key numbers:**")
        K.append("")
        for ln in s["work"].split("\n"):
            K.append(f"> {ln}" if ln else ">")
        K.append("")
        K.append(f"**Rubric:** {s['rubric']}")
        K.append("")
    K.append("## Coverage check")
    K.append("")
    from collections import Counter
    cnt = Counter(q["topic"] for q in mc)
    K.append("| Topic | MC items | SA |")
    K.append("|---|---|---|")
    sa_topics = {"S1": "3.6", "S2": "3.7", "S3": "3.8", "S4": "3.4+3.5"}
    for t in ["3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9"]:
        sa_hit = ", ".join(k for k, v in sa_topics.items() if t in v)
        K.append(f"| {t} | {cnt.get(t, 0)} | {sa_hit or '—'} |")
    K.append("| **Total** | **30 × 2 = 60** | **4 × 10 = 40** |")
    K.append("")
    teacher_md = "\n".join(K)
    return student_md, teacher_md, mc, sas


# ---------------------------------------------------------------- main


def main(argv: list[str]) -> int:
    no_pdf = "--no-pdf" in argv
    packs = json.loads((DATA / "packs.json").read_text())

    raws = {}
    for tk in ("AAPL", "DAL", "WMT", "NKE", "MCD", "WE"):
        f = DATA / f"{tk}.json"
        if f.exists():
            raws[tk] = json.loads(f.read_text())

    seed_map = {v[0]: i + 1 for i, v in enumerate(VERSIONS)}
    all_keys = {}
    for vletter, key, short in VERSIONS:
        stu, tea, mc, sas = build_version(vletter, key, short, packs, raws, seed_map[vletter])
        (OUT / f"Unit 3 Final Exam (Version {vletter} — {short}).md").write_text(stu, encoding="utf-8")
        all_keys[vletter] = tea
        # verify totals
        assert len(mc) == 30, f"{vletter}: {len(mc)} MC items"
        assert sum(1 for q in mc if q["ans"] in LETTERS) == 30
        rubric_total = 0
        print(f"✓ Version {vletter} ({key}) built — MC answers: "
              + "".join(q["ans"] for q in mc))

    combined = ["# Unit 3 Final Exam — Answer Keys (Versions A–G)", "",
                "> **Teacher copy.** Each version sits on a different real company; MC option order is "
                "seeded per version. All numeric answers were computed from the verified statement packs "
                "(exam_data/packs.json).", ""]
    for vletter, _, short in VERSIONS:
        combined += [all_keys[vletter], "", "---", ""]
    (OUT / "Unit 3 Final Exam — Answer Key (All Versions).md").write_text(
        "\n".join(combined), encoding="utf-8")
    print("✓ Answer key (All Versions) written")

    if not no_pdf:
        render_pdfs()
    return 0


def render_pdfs():
    spec = importlib.util.spec_from_file_location(
        "bep", "/home/feng/文档/Obsidian Vault/AP Business with Personal Finance/Mid-Term Exam/build_exam_pdf.py")
    bep = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bep)

    jobs = []
    for vletter, key, short in VERSIONS:
        jobs.append((f"Unit 3 Final Exam (Version {vletter} — {short})",
                     f"Unit 3 Final Exam · Version {vletter}"))
    jobs.append(("Unit 3 Final Exam — Answer Key (All Versions)",
                 "Unit 3 Final Exam · Answer Key"))

    for stem, footer in jobs:
        md_path = OUT / f"{stem}.md"
        pdf_path = OUT / f"{stem}.pdf"
        md = md_path.read_text(encoding="utf-8")
        teacher_mark = "## 出题说明"
        bep.render_pdf(md, pdf_path, footer=footer, teacher_mark=teacher_mark,
                       title=stem)
        print(f"  ✓ PDF: {pdf_path.name}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
