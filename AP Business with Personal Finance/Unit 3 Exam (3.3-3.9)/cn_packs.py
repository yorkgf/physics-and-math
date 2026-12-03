#!/usr/bin/env python3
"""Build the two A-share packs (Yili FY2025, Haitian FY2025) in the same schema
as exam_datapack.py, from figures transcribed off the consolidated statements
of the annual reports downloaded from cninfo:

  Yili    http://static.cninfo.com.cn/finalpage/2026-04-30/1225259562.PDF
          (合并资产负债表 p.78-79 · 合并利润表 p.82-83 · 合并现金流量表 p.85-86)
  Haitian http://static.cninfo.com.cn/finalpage/2026-03-27/1225038237.PDF
          (合并资产负债表 p.86-87 · 合并利润表 p.90-91 · 合并现金流量表 p.93-95)

All values in CNY MILLIONS, rounded to 1 dp. English labels are my translation;
the Chinese original label is kept in parentheses on the data booklet.

Run:  python3 cn_packs.py     → merges YILI + HTHT into exam_data/packs.json
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "exam_data"


def r(label_cn, label_en, v25, v24):
    # label_cn is provenance only (maps this row to the Chinese filing line) —
    # student-facing output stays English-only (Feng 2026-12-03: 即使是
    # 中国企业也不要出现中文说明).
    return {"label": label_en, "v": [round(v25, 1), round(v24, 1)]}


# ---------------------------------------------------------------- Yili
# printed pages 78-79 (BS), 82-83 (IS), 85-86 (CF); 单位: 元 → millions /1e6
YILI_IS = [
    r("营业总收入", "Total operating revenue", 115931.1, 115779.6),
    r("营业收入", "Operating revenue", 115636.2, 115393.3),
    r("营业成本", "Cost of sales", 75653.8, 76298.8),
    r("税金及附加", "Taxes and surcharges", 672.5, 732.8),
    r("销售费用", "Selling expenses", 21544.6, 21982.3),
    r("管理费用", "Administrative expenses", 4695.6, 4465.1),
    r("研发费用", "R&D expenses", 915.0, 870.0),
    r("财务费用（其中利息费用 1,366.4）", "Financial expenses (interest expense 1,366.4)", -690.9, -591.6),
    r("投资收益", "Investment income", 147.2, 2417.3),
    r("资产减值损失", "Impairment loss on assets", -730.4, -4675.8),
    r("营业利润", "Operating profit", 13527.8, 10181.8),
    r("利润总额", "Total profit (pre-tax)", 12993.8, 10126.7),
    r("所得税费用", "Income tax expense", 1479.9, 1663.0),
    r("净利润", "Net profit", 11513.9, 8463.7),
    r("归属于母公司股东的净利润", "Net profit attributable to shareholders of the parent", 11565.2, 8452.9),
]
YILI_BS = [
    r("货币资金", "Cash and cash equivalents", 19494.9, 25404.3),
    r("应收账款", "Accounts receivable", 2987.4, 2878.4),
    r("存货", "Inventories", 10823.1, 10744.7),
    r("一年内到期的非流动资产", "Non-current assets due within one year", 13695.3, 8907.3),
    r("其他流动资产", "Other current assets", 17842.5, 17125.5),
    r("流动资产合计", "Total current assets", 66369.7, 66619.4),
    r("固定资产", "Fixed assets", 34386.3, 34618.5),
    r("在建工程", "Construction in progress", 1357.3, 2955.2),
    r("无形资产", "Intangible assets", 4755.4, 4780.1),
    r("商誉", "Goodwill", 2181.5, 2336.6),
    r("其他非流动资产", "Other non-current assets", 28747.3, 29259.3),
    r("非流动资产合计", "Total non-current assets", 85728.8, 87098.6),
    r("资产总计", "Total assets", 152098.5, 153718.0),
    r("短期借款", "Short-term borrowings", 45630.6, 36354.6),
    r("应付账款", "Accounts payable", 11479.4, 12312.9),
    r("合同负债", "Contract liabilities (advances from customers)", 10564.2, 12072.8),
    r("应付职工薪酬", "Employee benefits payable", 3729.5, 3777.1),
    r("一年内到期的非流动负债", "Non-current liabilities due within one year", 4414.7, 9229.5),
    r("其他流动负债", "Other current liabilities", 10445.8, 11428.7),
    r("流动负债合计", "Total current liabilities", 91053.0, 89924.5),
    r("长期借款", "Long-term borrowings", 472.5, 4686.5),
    r("租赁负债", "Lease liabilities", 288.5, 262.9),
    r("非流动负债合计", "Total non-current liabilities", 2501.2, 6785.8),
    r("负债合计", "Total liabilities", 93554.2, 96710.4),
    r("实收资本（股本）", "Share capital", 6325.4, 6365.9),
    r("资本公积", "Capital reserve", 12262.3, 13211.5),
    r("盈余公积", "Surplus reserve", 3200.1, 3200.1),
    r("未分配利润", "Retained profits", 33041.1, 32229.0),
    r("归属于母公司所有者权益合计", "Equity attributable to owners of the parent", 54655.7, 53179.9),
    r("少数股东权益", "Minority interests", 3888.6, 3827.7),
    r("所有者权益合计", "Total owners' equity", 58544.3, 57007.7),
    r("负债和所有者权益总计", "Total liabilities and owners' equity", 152098.5, 153718.0),
]
YILI_CF = [
    r("销售商品、提供劳务收到的现金", "Cash received from sales of goods and services", 125776.0, 130651.8),
    r("收到的税费返还", "Tax refunds received", 366.7, 713.7),
    r("经营活动现金流入小计", "Subtotal: cash inflows from operating activities", 128836.4, 135277.2),
    r("购买商品、接受劳务支付的现金", "Cash paid for goods and services", 91266.1, 91253.7),
    r("支付给职工及为职工支付的现金", "Cash paid to and on behalf of employees", 14188.1, 13861.6),
    r("支付的各项税费", "Taxes paid", 6854.2, 6729.5),
    r("经营活动现金流出小计", "Subtotal: cash outflows from operating activities", 114492.5, 113537.5),
    r("经营活动产生的现金流量净额", "Net cash flow from operating activities", 14343.9, 21739.7),
    r("购建固定资产支付的现金", "Cash paid for fixed assets, intangibles and other long-term assets (capex)", -3036.6, -3978.3),
    r("投资支付的现金", "Cash paid for investments", -36128.5, -34254.3),
    r("收回投资收到的现金", "Cash received from disposing of investments", 30315.3, 5405.9),
    r("投资活动产生的现金流量净额", "Net cash flow from investing activities", -7796.3, -32709.4),
    r("取得借款收到的现金", "Cash received from borrowings", 234471.4, 218831.0),
    r("偿还债务支付的现金", "Cash repaid for debts", -235559.9, -216297.9),
    r("分配股利、利润或偿付利息支付的现金", "Dividends and interest paid", -12024.8, -9092.3),
    r("筹资活动产生的现金流量净额", "Net cash flow from financing activities", -13472.9, -7277.9),
    r("汇率变动对现金的影响", "Effect of exchange rate changes on cash", 56.4, -18.0),
    r("现金及现金等价物净增加额", "Net increase in cash and cash equivalents", -6868.9, -18265.6),
    r("期初现金及现金等价物余额", "Cash and cash equivalents at beginning of year", 24546.5, 42812.1),
    r("期末现金及现金等价物余额", "Cash and cash equivalents at end of year", 17677.6, 24546.5),
]

# ---------------------------------------------------------------- Haitian
# printed pages 86-87 (BS), 90-91 (IS), 93-95 (CF)
HTHT_IS = [
    r("营业总收入", "Total operating revenue", 28873.4, 26904.5),
    r("营业收入", "Operating revenue", 28873.4, 26904.5),
    r("营业成本", "Cost of sales", 17259.7, 16956.8),
    r("税金及附加", "Taxes and surcharges", 247.9, 227.6),
    r("销售费用", "Selling expenses", 1933.2, 1628.6),
    r("管理费用", "Administrative expenses", 700.0, 579.8),
    r("研发费用", "R&D expenses", 915.0, 846.8),
    r("财务费用（其中利息费用 25.5）", "Financial expenses (interest expense 25.5)", -456.0, -509.1),
    r("投资收益", "Investment income", 18.4, 18.5),
    r("公允价值变动收益", "Gains from changes in fair value", 217.3, 218.8),
    r("资产减值损失", "Impairment loss on assets", -3.2, -99.6),
    r("营业利润", "Operating profit", 8664.3, 7506.1),
    r("利润总额", "Total profit (pre-tax)", 8595.4, 7512.6),
    r("所得税费用", "Income tax expense", 1550.0, 1157.2),
    r("净利润", "Net profit", 7045.5, 6355.4),
    r("归属于母公司股东的净利润", "Net profit attributable to shareholders of the parent", 7038.5, 6343.6),
]
HTHT_BS = [
    r("货币资金", "Cash and cash equivalents", 24603.7, 22123.7),
    r("交易性金融资产", "Financial assets at fair value (trading)", 10105.5, 7617.6),
    r("应收账款", "Accounts receivable", 295.6, 242.3),
    r("存货", "Inventories", 2407.7, 2525.3),
    r("其他流动资产", "Other current assets", 398.5, 289.0),
    r("流动资产合计", "Total current assets", 37983.7, 32852.8),
    r("固定资产", "Fixed assets", 5223.5, 5059.7),
    r("在建工程", "Construction in progress", 1649.5, 1475.6),
    r("无形资产", "Intangible assets", 865.5, 874.6),
    r("商誉", "Goodwill", 112.9, 112.9),
    r("其他非流动资产", "Other non-current assets", 5912.0, 61.2),
    r("非流动资产合计", "Total non-current assets", 14200.2, 8022.3),
    r("资产总计", "Total assets", 52183.9, 40875.1),
    r("短期借款", "Short-term borrowings", 140.9, 293.5),
    r("应付票据", "Notes payable", 1266.9, 586.5),
    r("应付账款", "Accounts payable", 1505.9, 1360.2),
    r("合同负债", "Contract liabilities (advances from customers)", 4128.5, 4335.3),
    r("应付职工薪酬", "Employee benefits payable", 712.2, 666.5),
    r("应交税费", "Taxes payable", 695.7, 414.4),
    r("流动负债合计", "Total current liabilities", 9853.4, 9005.8),
    r("租赁负债", "Lease liabilities", 60.6, 28.6),
    r("递延收益", "Deferred income", 398.1, 361.1),
    r("非流动负债合计", "Total non-current liabilities", 490.9, 473.3),
    r("负债合计", "Total liabilities", 10344.3, 9479.1),
    r("实收资本（股本）", "Share capital", 5851.8, 5560.6),
    r("资本公积", "Capital reserve", 9398.3, 152.5),
    r("盈余公积", "Surplus reserve", 2944.5, 2798.9),
    r("未分配利润", "Retained profits", 23552.8, 22946.4),
    r("归属于母公司所有者权益合计", "Equity attributable to owners of the parent", 41329.6, 30889.5),
    r("少数股东权益", "Minority interests", 510.1, 506.5),
    r("所有者权益合计", "Total owners' equity", 41839.7, 31396.0),
    r("负债和所有者权益总计", "Total liabilities and owners' equity", 52183.9, 40875.1),
]
HTHT_CF = [
    r("销售商品、提供劳务收到的现金", "Cash received from sales of goods and services", 33127.4, 30387.8),
    r("经营活动现金流入小计", "Subtotal: cash inflows from operating activities", 33326.9, 30616.2),
    r("购买商品、接受劳务支付的现金", "Cash paid for goods and services", 18485.6, 17097.7),
    r("支付给职工及为职工支付的现金", "Cash paid to and on behalf of employees", 2058.6, 1829.2),
    r("支付的各项税费", "Taxes paid", 2927.7, 2624.6),
    r("经营活动现金流出小计", "Subtotal: cash outflows from operating activities", 25580.9, 23776.0),
    r("经营活动产生的现金流量净额", "Net cash flow from operating activities", 7746.0, 6840.2),
    r("购建固定资产支付的现金", "Cash paid for fixed assets, intangibles and other long-term assets (capex)", -1283.6, -1576.2),
    r("投资支付的现金", "Cash paid for investments", -27036.3, -16984.7),
    r("收回投资收到的现金", "Cash received from disposing of investments", 13834.2, 14004.1),
    r("投资活动产生的现金流量净额", "Net cash flow from investing activities", -13729.8, -3772.3),
    r("吸收投资收到的现金", "Cash received from capital contributions (share issuance)", 9577.8, 0.0),
    r("取得借款收到的现金", "Cash received from borrowings", 182.3, 356.5),
    r("偿还债务支付的现金", "Cash repaid for debts", -363.7, -465.4),
    r("分配股利、利润或偿付利息支付的现金", "Dividends and interest paid", -6312.9, -3689.8),
    r("筹资活动产生的现金流量净额", "Net cash flow from financing activities", 3663.4, -4002.4),
    r("汇率变动对现金的影响", "Effect of exchange rate changes on cash", -49.9, 0.6),
    r("现金及现金等价物净增加额", "Net increase in cash and cash equivalents", -2370.3, -933.9),
    r("期初现金及现金等价物余额", "Cash and cash equivalents at beginning of year", 11915.8, 12849.7),
    r("期末现金及现金等价物余额", "Cash and cash equivalents at end of year", 9545.5, 11915.8),
]


def cn_pack(tk: str, name_en: str, name_cn: str, is_r, bs_r, cf_r) -> dict:
    """Shape an A-share pack into the same schema exam_datapack produces."""
    rev_row = next(x for x in is_r if "Operating revenue" in x["label"])
    cogs_row = next(x for x in is_r if "Cost of sales" in x["label"])
    profit_row = next(x for x in is_r if "Operating profit" in x["label"])
    pretax_row = next(x for x in is_r if "Total profit" in x["label"])
    tax_row = next(x for x in is_r if "Income tax" in x["label"])
    ni_row = next(x for x in is_r if x["label"] == "Net profit")
    sell_row = next(x for x in is_r if "Selling expenses" in x["label"])
    rev, cogs = rev_row["v"][0], cogs_row["v"][0]
    rev_p, _ = rev_row["v"][1], cogs_row["v"][1]
    gross = round(rev - cogs, 1)
    ni = ni_row["v"][0]
    ni_p = ni_row["v"][1]
    op = profit_row["v"][0]
    pre = pretax_row["v"][0]
    tax = tax_row["v"][0]

    def bs_field(en_label, i=0):
        row = next(x for x in bs_r if x["label"].startswith(en_label))
        return row["v"][i]

    def cf_field(en_label):
        row = next(x for x in cf_r if x["label"].startswith(en_label))
        return row["v"][0]

    is0 = {
        "revenue": rev, "cogs": cogs, "gross_profit": gross,
        "opex": None, "operating_income": op, "pretax": pre, "tax": tax,
        "net_income": ni, "_has_gross": True,
        "gross_margin_pct": round(gross / rev * 100, 1),
        "net_margin_pct": round(ni / rev * 100, 1),
        "op_margin_pct": round(op / rev * 100, 1),
        "rev_growth_pct": round((rev / rev_p - 1) * 100, 1),
        "ni_growth_pct": round((ni / ni_p - 1) * 100, 1),
        "_nci": 0.0,
        "selling_expense": sell_row["v"][0],
    }
    is1 = {
        "revenue": rev_p, "cogs": cogs_row["v"][1],
        "gross_profit": round(rev_p - cogs_row["v"][1], 1),
        "operating_income": profit_row["v"][1], "pretax": pretax_row["v"][1],
        "tax": tax_row["v"][1], "net_income": ni_p,
        "gross_margin_pct": round((rev_p - cogs_row["v"][1]) / rev_p * 100, 1),
        "net_margin_pct": round(ni_p / rev_p * 100, 1),
        "op_margin_pct": round(profit_row["v"][1] / rev_p * 100, 1),
    }
    bs0 = {
        "cash": bs_field("Cash and cash equivalents", 0),
        "receivables": bs_field("Accounts receivable", 0),
        "inventory": bs_field("Inventories", 0),
        "ppne": bs_field("Fixed assets", 0),
        "total_current_assets": bs_field("Total current assets", 0),
        "total_assets": bs_field("Total assets", 0),
        "total_current_liabilities": bs_field("Total current liabilities", 0),
        "total_liabilities": bs_field("Total liabilities", 0),
        "total_equity": bs_field("Total owners' equity", 0),
        "retained_earnings": bs_field("Retained profits", 0),
        "_mezzanine": 0.0,
    }
    bs1 = {
        "cash": bs_field("Cash and cash equivalents", 1),
        "receivables": bs_field("Accounts receivable", 1),
        "inventory": bs_field("Inventories", 1),
        "ppne": bs_field("Fixed assets", 1),
        "total_current_assets": bs_field("Total current assets", 1),
        "total_assets": bs_field("Total assets", 1),
        "total_current_liabilities": bs_field("Total current liabilities", 1),
        "total_liabilities": bs_field("Total liabilities", 1),
        "total_equity": bs_field("Total owners' equity", 1),
        "retained_earnings": bs_field("Retained profits", 1),
        "_mezzanine": 0.0,
    }
    for b, which in ((bs0, 0), (bs1, 1)):
        b["working_capital"] = round(b["total_current_assets"] - b["total_current_liabilities"], 1)
        b["current_ratio"] = round(b["total_current_assets"] / b["total_current_liabilities"], 2)
        b["liab_to_assets_pct"] = round(b["total_liabilities"] / b["total_assets"] * 100, 1)
    cf0 = {
        "cf_net_income": ni, "dna": None,
        "op_cf": cf_field("Net cash flow from operating"),
        "inv_cf": cf_field("Net cash flow from investing"),
        "fin_cf": cf_field("Net cash flow from financing"),
        "fx": cf_field("Effect of exchange rate"),
        "net_change": cf_field("Net increase in cash"),
        "beg_cash": cf_field("Cash and cash equivalents at beginning"),
        "end_cash": cf_field("Cash and cash equivalents at end"),
        "capex": cf_field("Cash paid for fixed assets"),
        "dividends": cf_field("Dividends and interest paid"),
        "buybacks": None,
        "top_wc": [], "top_noncash": [],
        "cash_from_customers": cf_field("Cash received from sales of goods"),
    }
    meta = {
        "YILI": {
            "name": "Inner Mongolia Yili Industrial Group Co., Ltd. (SH 600887)",
            "accn": "cninfo finalpage 1225259562",
            "filed": "2026-04-30",
            "source": "http://static.cninfo.com.cn/finalpage/2026-04-30/1225259562.PDF",
            "note": "Consolidated statements, translated from the Chinese original. "
                    "Pages 78-79 (BS), 82-83 (IS), 85-86 (CF) of the FY2025 annual report.",
        },
        "HTHT": {
            "name": "Foshan Haitian Flavouring & Food Co., Ltd. (SH 603288)",
            "accn": "cninfo finalpage 1225038237",
            "filed": "2026-03-27",
            "source": "http://static.cninfo.com.cn/finalpage/2026-03-27/1225038237.PDF",
            "note": "Consolidated statements, translated from the Chinese original. "
                    "Pages 86-87 (BS), 90-91 (IS), 93-95 (CF) of the FY2025 annual report.",
        },
    }[tk]
    return {
        "ticker": tk, "name": meta["name"], "accn": meta["accn"], "filed": meta["filed"],
        "source": meta["source"], "currency": "CNY", "cn_note": meta["note"],
        "date_is": "FY2025 (year ended Dec. 31, 2025)", "date_is_prior": "FY2024 (year ended Dec. 31, 2024)",
        "date_bs": "Dec. 31, 2025", "date_bs_prior": "Dec. 31, 2024",
        "is": is0, "is_prior": is1, "bs": bs0, "bs_prior": bs1, "cf": cf0,
        "booklet": {"is": is_r, "bs": bs_r, "cf": cf_r},
    }


def main() -> int:
    packs_path = DATA / "packs.json"
    packs = json.loads(packs_path.read_text())
    yili = cn_pack("YILI", None, None, YILI_IS, YILI_BS, YILI_CF)
    htht = cn_pack("HTHT", None, None, HTHT_IS, HTHT_BS, HTHT_CF)
    packs["YILI"], packs["HTHT"] = yili, htht
    packs_path.write_text(json.dumps(packs, ensure_ascii=False, indent=1), encoding="utf-8")

    # footing checks for the two A-share packs
    tol = 1.5
    errs = []
    for tk in ("YILI", "HTHT"):
        p = packs[tk]
        errs += [f"{tk} BS: {p['bs']['total_liabilities'] + p['bs']['total_equity']:.1f} != {p['bs']['total_assets']:.1f}"]
        errs = errs[:-1] if abs(p['bs']['total_liabilities'] + p['bs']['total_equity'] - p['bs']['total_assets']) <= tol else errs
        d = p["is"]["pretax"] - p["is"]["tax"] - p["is"]["net_income"]
        if abs(d) > tol:
            errs.append(f"{tk} IS pretax-tax-NI = {d:.1f}")
        d = p["cf"]["op_cf"] + p["cf"]["inv_cf"] + p["cf"]["fin_cf"] + p["cf"]["fx"] - p["cf"]["net_change"]
        if abs(d) > tol:
            errs.append(f"{tk} CF O+I+F+FX-chg = {d:.1f}")
        d = p["cf"]["beg_cash"] + p["cf"]["net_change"] - p["cf"]["end_cash"]
        if abs(d) > tol:
            errs.append(f"{tk} CF beg+chg-end = {d:.1f}")
    if errs:
        print("FOOTING ERRORS:")
        for e in errs:
            print("  !", e)
        return 1
    print("YILI + HTHT packs built and footings verified ✓")
    for tk in ("YILI", "HTHT"):
        p = packs[tk]
        print(f"  {tk}: rev={p['is']['revenue']:,.0f} GM%={p['is']['gross_margin_pct']} NI={p['is']['net_income']:,.0f} "
              f"assets={p['bs']['total_assets']:,.0f} eq={p['bs']['total_equity']:,.0f} opCF={p['cf']['op_cf']:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
