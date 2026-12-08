#!/usr/bin/env python3
"""Build Quiz 3 (Dec. 18, 2026) — questions ×21 + data booklets ×40.

参照期中考试的式样：
  · 每本小册 = 期中式封面 2 页（考前须知 + 中文诚信承诺书）+ 试卷正文（含 Data Booklet）
  · 首页 = 考试说明 + Section A 涂卡示例（与期中一致）
  · 页脚 = AP Business with Personal Finance · Quiz 3 · Version X · Page n / N
  · 90 分钟；允许使用安静、非可编程计算器；考试日期 Dec. 18, 2026
  · 双面打印：每本补足偶数页，下一本从新的一页正面开始
  · 打印合订本试题部分：A–G 循环 3 遍 = 21 份，不含 DATA BOOKLET
  · 打印合订本附表部分：A–G 循环至 40 份（最后追加 A–E），供纸考及机考学生使用

    python3 build_quiz3_exam.py                # 生成试题 21 份 + 附表 40 份的合订 PDF
    python3 build_quiz3_exam.py --no-batch     # 只生成 7 本单卷 PDF
"""
from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

from pypdf import PdfReader, PdfWriter

import make_cover

HERE = Path(__file__).resolve().parent
MIDTERM = HERE.parent / "Mid-Term Exam"
OUTDIR = HERE / "Quiz 3 2026-12-18"
COVER = HERE / "Cover — Quiz 3.pdf"

VERSIONS = [
    ("A", "Apple"), ("B", "Delta"), ("C", "Walmart"), ("D", "Nike"),
    ("E", "McDonald's"), ("F", "Yili"), ("G", "Haitian"),
]
ROTATION = "ABCDEFG"

# 每个小题 (a)(b)(c)(d) 后面固定 4 行带下划线的答题线
ANSWER4 = "```answer2x\n" + "\n".join(["_"] * 4) + "\n```"
# 双面打印用：blank = 空白页，newpage = 强制另起一页
EXTRA_CSS = """
.blank { break-before: page; break-after: page; }
.newpage { break-before: page; }
"""
N_QUESTION_COPIES = 21
N_DATA_COPIES = 40
DATA_BOOKLET_PAGES = 3

# ---- 沿用期中考试的 Markdown→PDF 渲染器（pandoc + weasyprint）----
spec = importlib.util.spec_from_file_location(
    "bep", MIDTERM / "build_exam_pdf.py")
bep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bep)

# 页脚换成月考 + 版本号；页码按“正文页 n / 正文总页数”（封面不计），与期中一致
bep.CSS_TEMPLATE = bep.CSS_TEMPLATE.replace(
    'content: "AP Business with Personal Finance · __FOOTER__ · Page " counter(page) " / " counter(pages);',
    'content: "AP Business with Personal Finance · __FOOTER__ · Page " counter(page) " / " counter(pages);')

# ---- 期中试卷首页的“涂卡示例”，原样搬到月考首页 ----
MARK_EXAMPLE = """## How to mark your answers in Section A (example)

Fill the circle **completely** with a dark pen or pencil, so that ◯ becomes ●, and leave every circle you are **not** choosing empty.

**Example.** Which action best protects a small business from running out of raw materials?

| Mark | Option |
|---|---|
| **●** | **A.** Sign a contract with a second supplier as a backup. — *the answer you chose: the circle is fully filled in* |
| **◯** | **B.** Buy all materials from the cheapest supplier. — *not chosen: the circle is left empty* |
| **◯** | **C.** Store two years of materials in the stockroom. |
| **◯** | **D.** Stop tracking supplier delivery times. |

- ✔ **Right:** one circle completely filled in (◯ → ●).
- ✘ **Wrong:** a tick ✓, a slash /, or a half-filled ring ⊘ in the circle; or two or more circles filled in on the same question — that question then scores **0**.
- If you change your mind, cross out the whole line of the old answer and write your new letter in the margin next to the question.
"""


def to_quiz3(md: str, letter: str, short: str) -> str:
    """Unit 3 Final Exam 卷源 -> 月考卷：只改抬头与首页说明，题目/数据不动。"""
    # 抬头：考试日期明确写在正文首页
    md = md.replace(
        "**AP Business with Personal Finance · Unit 3 (CED 3.3–3.9) · 100 points · 90 minutes**",
        "**AP Business with Personal Finance · Unit 3 (CED 3.3–3.9) · 100 points · 90 minutes**\n\n"
        "**Exam date: December 18, 2026**",
        1,
    )
    # 标题改成 Quiz 3，并保留版本标识
    md = md.replace(
        f"# Unit 3 Final Exam — Version {letter} ({short})",
        f"# Quiz 3 Instructions — Version {letter} ({short})",
        1,
    )
    # 计算器规则与期中“特别说明”一致：全卷可用
    md = md.replace(
        "- You may use a silent, non-programmable calculator. No phones or other devices.",
        "- **Calculators are permitted:** you may use a silent, non-programmable calculator in **all "
        "sections**. No phones or other electronic devices.",
        1,
    )
    # 涂卡示例插在第一页说明之后、分页符之前（与期中首页结构一致）
    md = md.replace(
        '<div class="page-break"></div>\n\n# SECTION A',
        MARK_EXAMPLE + '\n<div class="page-break"></div>\n\n# SECTION A',
        1,
    )
    return md


# 小题编号只认 (a)–(d)；S4 的成本清单里的 (i)–(vi) 不是小题，不能切开
SUBQ_RE = re.compile(r"^\((?:a|b|c|d)\) ")
S_HEAD_RE = re.compile(r"^\*\*S\d+\.", re.M)


def per_subquestion_rules(md: str) -> str:
    """每道简答题：删掉题末的大块答题区，在每个小题 (a)(b)(c)(d) 后面加 4 行答题线。

    一次性遍历原卷里每个大答题区（避免插入的 4 行答题区被再次识别而死循环）。
    小题只认 (a)–(d)；S4 的成本清单 (i)–(vi) 不是小题，不能切开。
    """
    blocks = list(re.finditer(r"```answer2x\n.*?```", md, re.S))
    out: list[str] = []
    last = 0
    for m in blocks:
        heads = list(S_HEAD_RE.finditer(md, 0, m.start()))
        if not heads:
            continue                       # 非简答题的答题区，原样保留
        head_start = heads[-1].start()
        region = md[head_start:m.start()]
        if "```answer2x" in region:
            continue                       # 已处理过的小题答题区，不再处理

        lines = region.split("\n")
        segments: list[tuple[bool, list[str]]] = []
        cur: list[str] = []
        cur_is_subq = False
        for ln in lines:
            if SUBQ_RE.match(ln):
                if cur:
                    segments.append((cur_is_subq, cur))
                cur, cur_is_subq = [ln], True
            else:
                cur.append(ln)
        if cur:
            segments.append((cur_is_subq, cur))

        rebuilt: list[str] = []
        for is_subq, seg in segments:
            if is_subq:
                # 转义行首 (a)/(b)/(c)/(d)，避免 pandoc 把它们重新编号成 1. 2. 3.
                seg = [re.sub(r"^\((a|b|c|d)\) ", r"\\(\1) ", seg[0])] + seg[1:]
            rebuilt.extend(seg)
            if is_subq:
                rebuilt.append("")
                rebuilt.append(ANSWER4)    # 每个小题后面 4 行带下划线的答题线
                rebuilt.append("")

        out.append(md[last:head_start])
        out.append("\n".join(rebuilt))
        last = m.end()
    out.append(md[last:])
    return "".join(out)

def render_version(letter: str, short: str) -> tuple[Path, int]:
    src = HERE / f"Unit 3 Final Exam (Version {letter} — {short}).md"
    if not src.exists():
        raise SystemExit(f"缺少卷源: {src.name}")
    md = to_quiz3(src.read_text(encoding="utf-8"), letter, short)
    md = per_subquestion_rules(md)

    # ---- DATA BOOKLET 单独成页并放到最后：先算正文奇偶，必要时补 1 张空白页，
    #      保证 Data Booklet 从纸张正面（奇数页）开始，学生可以直接撕下。----
    idx = md.index("# DATA BOOKLET")
    head, data = md[:idx], md[idx:]
    # 附表可能发给机考学生单独使用，因此首页大标题必须直接标明对应卷别，
    # 不能只靠页脚的小字 Version X。
    data = re.sub(
        r"^# DATA BOOKLET.*$",
        f"# DATA BOOKLET — QUIZ 3 VERSION {letter} ({short})",
        data,
        count=1,
        flags=re.MULTILINE,
    )
    head = re.sub(r"\n*<div class=\"page-break\"></div>\s*$", "\n", head)

    trial = OUTDIR / f"_trial_{letter}.pdf"
    bep.render_pdf(head, trial, footer="trial", teacher_mark="## 出题说明",
                   title="trial", extra_css=EXTRA_CSS)
    q_pages = len(PdfReader(str(trial)).pages)
    trial.unlink()
    blank = q_pages % 2                 # 正文为奇数页 -> 补 1 空白页，Data Booklet 落在奇数页
    sep = ("\n<div class=\"blank\"></div>\n<div class=\"newpage\"></div>\n\n" if blank
           else "\n<div class=\"newpage\"></div>\n\n")
    md = head + sep + data

    body = OUTDIR / f"Quiz 3 (Version {letter} — {short}) — body.pdf"
    bep.render_pdf(
        md, body,
        footer=f"Quiz 3 · Version {letter} ({short})",
        teacher_mark="## 出题说明",
        title=f"Quiz 3 — Version {letter} ({short})",
        extra_css=EXTRA_CSS,
    )
    body_pages = len(PdfReader(str(body)).pages)
    data_start = q_pages + blank + 1     # Data Booklet 起始正文页码
    print(f"    正文 {q_pages} 页 + 空白 {blank} 页 -> Data Booklet 从第 {data_start} 页开始"
          f"（{'奇数页/纸张正面 ✓' if data_start % 2 else '偶数页 ✗'}）")

    # 小册 = 对应版本的封面 2 页 + 正文；奇数页补 1 空白页，便于双面打印分册。
    # 封面标题明确标注 AP Business & Finance (A) … (G)，避免装订/分发时混卷。
    booklet = OUTDIR / f"Quiz 3 (Version {letter} — {short}).pdf"
    version_cover = OUTDIR / f"_cover_{letter}.pdf"
    make_cover.build_cover(version=letter, out=version_cover)
    cover_r, body_r = PdfReader(str(version_cover)), PdfReader(str(body))
    w = PdfWriter()
    for p in cover_r.pages:
        w.add_page(p)
    for p in body_r.pages:
        w.add_page(p)
    total = 2 + body_pages
    if total % 2:
        box = body_r.pages[0].mediabox
        w.add_blank_page(width=float(box.width), height=float(box.height))
        total += 1
    with open(booklet, "wb") as f:
        w.write(f)
    body.unlink()
    version_cover.unlink()
    return booklet, total


def build_answer_key() -> Path:
    """教师用答案册（7 版答案 + Section B 范文与评分细则）。"""
    src_md = HERE / "Unit 3 Final Exam — Answer Key (All Versions).md"
    md = src_md.read_text(encoding="utf-8")
    md = md.replace("# Unit 3 Final Exam — Answer Keys (Versions A–G)",
                    "# Quiz 3 — Answer Keys (Versions A–G)", 1)
    md = md.replace(
        "> **Teacher copy.**",
        "> **Teacher copy.** Exam date: December 18, 2026 · 90 minutes · calculators permitted. ",
        1,
    )
    out = OUTDIR / "Quiz 3 — Answer Key (All Versions).pdf"
    bep.render_pdf(md, out, footer="Quiz 3 · Answer Key",
                   teacher_mark="## 出题说明", title="Quiz 3 — Answer Keys")
    return out


def rotated_order(count: int) -> str:
    cycles = (count + len(ROTATION) - 1) // len(ROTATION)
    return (ROTATION * cycles)[:count]


def split_booklet(reader: PdfReader) -> tuple[list, list]:
    """把完整单卷拆成试题（封面 + 题目）和 3 页财务报表附表。"""
    starts = [
        i for i, page in enumerate(reader.pages)
        if page.extract_text().startswith("DATA BOOKLET")
    ]
    if len(starts) != 1:
        raise ValueError(f"无法唯一定位 DATA BOOKLET：{starts}")
    start = starts[0]
    questions = list(reader.pages[:start])
    data = list(reader.pages[start:start + DATA_BOOKLET_PAGES])
    if len(questions) % 2 or len(data) != DATA_BOOKLET_PAGES:
        raise ValueError("单卷页数结构不符合双面打印要求")
    return questions, data


def build_print_pack(booklets: dict[str, tuple[Path, int]]) -> Path:
    """试题 21 份在前、财务报表附表 40 份在后，分别适配双面打印。"""
    question_order = rotated_order(N_QUESTION_COPIES)
    data_order = rotated_order(N_DATA_COPIES)
    split = {
        letter: split_booklet(PdfReader(str(path)))
        for letter, (path, _) in booklets.items()
    }
    out = OUTDIR / (
        f"Quiz 3 — Print Pack (Questions ×{N_QUESTION_COPIES} + "
        f"Data Booklets ×{N_DATA_COPIES}).pdf"
    )
    w = PdfWriter()
    for letter in question_order:
        for page in split[letter][0]:
            w.add_page(page)
    question_pages = len(w.pages)
    for letter in data_order:
        data = split[letter][1]
        for page in data:
            w.add_page(page)
        if len(data) % 2:
            box = data[0].mediabox
            w.add_blank_page(width=float(box.width), height=float(box.height))
    try:
        w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    except TypeError:                              # 老版本 pypdf
        w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    with open(out, "wb") as f:
        w.write(f)

    pages_total = len(w.pages)
    q_tally, d_tally = Counter(question_order), Counter(data_order)
    q_detail = "、".join(f"{k}×{q_tally[k]}" for k in sorted(q_tally))
    d_detail = "、".join(f"{k}×{d_tally[k]}" for k in sorted(d_tally))
    print(f"\n已生成: {out.name}")
    print(f"  试题 {N_QUESTION_COPIES} 份（{q_detail}），{question_pages} 页；不含附表")
    print(f"  附表 {N_DATA_COPIES} 份（{d_detail}），{pages_total - question_pages} 页")
    print(f"  合计 {pages_total} 页 = {pages_total // 2} 张纸（双面）")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-batch", action="store_true", help="只生成 7 本单卷，不合订")
    args = ap.parse_args()

    if not COVER.exists():
        raise SystemExit(f"缺少月考封面: {COVER.name}（先运行 make_cover.py）")
    OUTDIR.mkdir(exist_ok=True)

    booklets: dict[str, tuple[Path, int]] = {}
    for letter, short in VERSIONS:
        p, pages = render_version(letter, short)
        booklets[letter] = (p, pages)
        print(f"✓ Version {letter} ({short}) — {pages} 页/本")

    key = build_answer_key()
    print(f"✓ 答案册: {key.name}（{len(PdfReader(str(key)).pages)} 页）")

    if args.no_batch:
        return 0

    build_print_pack(booklets)
    for letter, short in VERSIONS:
        print(f"  {letter} ({short}): {booklets[letter][1]} 页/本")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
