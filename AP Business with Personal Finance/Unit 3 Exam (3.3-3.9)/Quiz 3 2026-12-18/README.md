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

# Quiz 3 — 2026-12-18（21 份，A–G 轮转 3 遍）

**打印合订本：[[Quiz 3 — 21 Copies (A–G ×3)]]**（336 页 / 双面 168 张纸）

题源为 [[Unit 3 Final Exam (Version A — Apple)]] 至 [[Unit 3 Final Exam (Version G — Haitian)]] 的 7 套平行卷，
按 **A B C D E F G** 循环 3 遍，共 21 本。每本封面沿用期中考试的式样（考前须知 + 中文考生常规要求与诚信考试承诺书）。

## 试卷结构（每本 100 分）

| Section | 题型 | 题数 | 每题 | 小计 |
|---|---|---|---|---|
| A | Multiple choice | 30 | 2 分 | **60 分（60%）** |
| B | Short answer | 4 | 10 分 | **40 分（40%）** |

- **Section A — 30 MC × 2 = 60 分**：Q1–Q30。
- **Section B — 4 SA × 10 = 40 分**：S1 收益表、S2 资产负债表、S3 现金流量表、S4 成本与盈亏平衡。
- **Ethics and financial reporting（3.9）不再出简答题，仅出选择题**：Q23–Q29 共 7 道。
- Q30 为 3.5 年回报率题（每版数字不同）。

## 简答题答题区

每道大题含 (a)(b)(c)(d) 四个小题，每个小题后固定 **4 行带下划线的答题线**，
共 16 个小题 × 4 行 = 64 行答题线，不再在大题末尾集中堆放空行。

## 本次调整（对照期中）

| 项目 | 期中 | Quiz 3 |
|---|---|---|
| 考试时间 | 120 mins | **90 mins** |
| 考试日期 | Nov. 10, 2026 | **Dec. 18, 2026** |
| 计算器 | 不允许（部分 section） | **全卷允许**（安静、非可编程计算器） |
| 卷别 | A/B/C × 若干 | **A–G × 3 = 21 本** |
| MC / SA 配比 | 45% / 55% | **30 题 60% / 4 题 40%** |
| 3.9 Ethics | 有简答题 S5 | **仅选择题（Q23–Q29）** |
| 简答题答题区 | 每道大题末尾集中空行 | **每个小题 (a)–(d) 后 4 行带下划线的答题线** |
| DATA BOOKLET | 混排在卷内 | **单独成册放在最后，可撕下** |

## 每本装订顺序（16 页 / 双面 8 张纸）

1. 封面：考试须知 + 中文考生常规要求与诚信考试承诺书（2 页）
2. 试卷正文：Instructions + 涂卡示例 + Section A + Section B（10 页）
3. **DATA BOOKLET**（3 页）—— **从纸张正面开始，撕下后不带任何试题内容**
4. 末页空白 1 页（补足偶数页，便于双面打印分册）

| 版本 | 公司 | 正文 | DATA BOOKLET | 末页空白 | 每本合计 |
|---|---|---|---|---|---|
| A | Apple | 10 | 3 | 1 | 16 |
| B | Delta | 10 | 3 | 1 | 16 |
| C | Walmart | 10 | 3 | 1 | 16 |
| D | Nike | 10 | 3 | 1 | 16 |
| E | McDonald's | 10 | 3 | 1 | 16 |
| F | Yili | 10 | 3 | 1 | 16 |
| G | Haitian | 10 | 3 | 1 | 16 |

7 本版本页数一致（16 页），双面打印后每本正好 8 张纸，下一本从新纸正面开始。
DATA BOOKLET 在所有版本中都落在小册第 13 页（正文第 11 页，奇数页 / 纸张正面），可整段撕下。

## 文件

- 合订本：[[Quiz 3 — 21 Copies (A–G ×3)]]
- 单卷：[[Quiz 3 (Version A — Apple)]] · [[Quiz 3 (Version B — Delta)]] · [[Quiz 3 (Version C — Walmart)]] · [[Quiz 3 (Version D — Nike)]] · [[Quiz 3 (Version E — McDonald's)]] · [[Quiz 3 (Version F — Yili)]] · [[Quiz 3 (Version G — Haitian)]]
- 教师用：[[Quiz 3 — Answer Key (All Versions)]]（23 页，7 版答案 + Section B 范文与评分细则）

## 重新生成

```bash
cd "AP Business with Personal Finance/Unit 3 Exam (3.3-3.9)"
python3 exam_build.py        # 重新生成 7 套卷源（30 MC + 4 SA）+ 答案册
python3 make_cover.py        # 生成 Quiz 3 封面（日期 12/18、90 mins、允许计算器）
python3 build_quiz3_exam.py  # 生成 7 本单卷 + 21 本合订本 + 答案册
```

页脚为 `AP Business with Personal Finance · Quiz 3 · Version X · Page n / N`，
页码从正文第 1 页起算（封面 2 页不计），与期中考试一致。
