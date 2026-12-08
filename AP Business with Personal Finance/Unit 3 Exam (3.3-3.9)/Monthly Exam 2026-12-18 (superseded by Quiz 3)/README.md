---
type: exam-package
unit: 3
topics: "3.3–3.9"
exam-date: 2026-12-18
minutes: 90
copies: 21
rotation: "A–G × 3"
built: 2026-12-07
---

# Unit 3 Monthly Exam — 2026-12-18（21 份，A–G 轮转 3 遍）

**打印合订本：[[Unit 3 Monthly Exam — 21 Copies (A–G ×3)]]**（270 页 / 双面 135 张纸）

题源为 [[Unit 3 Final Exam (Version A — Apple)]] 至 [[Unit 3 Final Exam (Version G — Haitian)]] 的 7 套平行卷，
按 **A B C D E F G** 循环 3 遍，共 21 本。每本封面沿用期中考试的式样（考前须知 + 中文考生常规要求与诚信考试承诺书），
正文含考试说明、涂卡示例、Section A/B 与 Data Booklet。

## 本次调整（对照期中）

| 项目 | 期中 | 本次月考 |
|---|---|---|
| 考试时间 | 120 mins | **90 mins** |
| 考试日期 | Nov. 10, 2026 | **Dec. 18, 2026** |
| 计算器 | 不允许（部分 section） | **全卷允许**（安静、非可编程计算器） |
| 卷别 | A/B/C × 若干 | **A–G × 3 = 21 本** |

## 每本页数（已补足偶数页，便于双面打印分册）

| 版本 | 公司 | 每本页数 | 小计 |
|---|---|---|---|
| A | Apple | 12 | 36 |
| B | Delta | 14 | 42 |
| C | Walmart | 14 | 42 |
| D | Nike | 12 | 36 |
| E | McDonald's | 14 | 42 |
| F | Yili | 12 | 36 |
| G | Haitian | 12 | 36 |

打印顺序：`A B C D E F G` × 3。合订本每本末尾（若为奇数页）已补空白页，
因此双面打印后下一本从新纸正面开始，不会与上一本印在同一张纸的两面。

## 文件

- 合订本：[[Unit 3 Monthly Exam — 21 Copies (A–G ×3)]]
- 单卷：[[Unit 3 Monthly Exam (Version A — Apple)]] · [[Unit 3 Monthly Exam (Version B — Delta)]] · [[Unit 3 Monthly Exam (Version C — Walmart)]] · [[Unit 3 Monthly Exam (Version D — Nike)]] · [[Unit 3 Monthly Exam (Version E — McDonald's)]] · [[Unit 3 Monthly Exam (Version F — Yili)]] · [[Unit 3 Monthly Exam (Version G — Haitian)]]
- 教师用：[[Unit 3 Monthly Exam — Answer Key (All Versions)]]（23 页，7 版答案 + Section B 范文与评分细则）

## 重新生成

```bash
cd "AP Business with Personal Finance/Unit 3 Exam (3.3-3.9)"
python3 make_cover.py           # 生成月考封面（日期 12/18、90 mins、允许计算器）
python3 build_monthly_exam.py   # 生成 7 本单卷 + 21 本合订本
```

页脚为 `AP Business with Personal Finance · Unit 3 Monthly Exam · Version X · Page n / N`，
页码从正文第 1 页起算（封面 2 页不计），与期中考试一致。
