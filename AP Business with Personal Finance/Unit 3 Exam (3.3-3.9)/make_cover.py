#!/usr/bin/env python3
"""派生月考封面：按期中考试封面的坐标 1:1 重排第 1 页，只更新三处内容。

更新内容：
  1. 日期      Nov.10, 2026  ->  Dec.18, 2026
  2. 考试时长  Time: 120 mins ->  Time: 90 mins
  3. 特别说明  禁止使用计算器 -> 允许使用计算器（红字）

其余（校徽锁版图、标题、考生须知、页 2 中文考生常规要求与诚信考试承诺书）
沿用期中考试封面原样。坐标取自 Cover.original.pdf 的字形框，字体用度量兼容
Times New Roman 的 Liberation Serif。

    python3 make_cover.py            # -> Cover — Quiz 3.pdf（通用封面）

build_quiz3_exam.py 也会调用 build_cover(version="A")，生成标题为
“AP Business & Finance (A)”的分版本封面；B–G 同理。
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
MID = HERE.parent / "Mid-Term Exam" / "Cover.original.pdf"
LOGO = HERE / "cover_logo.jpg"
OUT = HERE / "Cover — Quiz 3.pdf"

# 期中原封面的排版常量（内容坐标系 = 距页面顶部 pt，与 PDF 内容流一致）
F_TOP = 14.05          # 顶栏字号
F_TITLE = 48.0         # 标题字号
F_SUB = 21.95          # Grade / Time / Student Name 字号
F_BODY = 12.0          # 考生须知字号
LINE = 13.8            # 考生须知行距

BULLET_X = 70.8        # 项目符号
TEXT_X = 77.64         # 正文左缘（悬挂缩进）

PAGE1_HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page { size: A4; margin: 0; }
html,body { margin:0; padding:0; }
.sheet { width:210mm; height:297mm; position:relative; overflow:hidden;
         font-family:"Liberation Serif","Times New Roman","DejaVu Serif",serif;
         color:#000; }
.a { position:absolute; line-height:1; white-space:nowrap; }
.top { font-size:14.05pt; }
.title { font-size:48pt; font-weight:bold; left:0; right:0; text-align:center;
         text-decoration:underline; text-decoration-thickness:1.37pt;
         text-underline-offset:7.5pt; }
.sub { font-size:21.95pt; font-weight:bold; left:0; right:0; text-align:center; }
.sub > span { text-decoration:underline; text-decoration-thickness:1.08pt;
              text-underline-offset:3.5pt; }
.name { font-size:21.95pt; font-weight:bold; }
.head { font-size:12pt; font-weight:bold; }
.rules { position:absolute; margin:0; padding:0; list-style:none;
         font-size:12pt; line-height:13.8pt; width:460pt; }
.rules li { position:relative; padding-left:6.84pt; }
.rules li::before { content:"•"; position:absolute; left:0; top:0; }
.special { color:#9a403e; font-weight:bold; font-size:12pt; }
</style></head><body><div class="sheet">

  <div class="a top" style="left:56.64pt;  top:57.6pt">Dec.18, 2026</div>
  <div class="a top" style="left:273.24pt; top:57.6pt">Semester 1</div>
  <div class="a top" style="left:433.08pt; top:57.6pt">Class of 2027/28</div>

  <img src="cover_logo.jpg" style="position:absolute;left:56.16pt;top:119.04pt;
       width:481.56pt;height:144.72pt">

  <div class="a title" style="top:344pt">AP Business &amp; Finance</div>

  <div class="a sub" style="top:395.5pt"><span>Grade: 11&amp;12</span></div>
  <div class="a sub" style="top:420.9pt"><span>Time: 90 mins</span></div>

  <div class="a name" style="left:162.84pt; top:472.1pt">Student Name: ____________</div>

  <div class="a head" style="left:56.64pt; top:496.7pt">Instructions to students:</div>
  <ul class="rules" style="left:70.8pt; top:509.66pt">
    <li>No food or drink to be brought into examination room.</li>
    <li>No cell phones/iPods are allowed during the examination at any time. You will be dismissed from the testing site if you are seen with one out. Please do not talk during the examination.</li>
    <li>If you have a problem please raise your hand and wait quietly for a teacher.</li>
    <li>Please do not open the examination booklet until directed to do so.</li>
    <li>Please ensure that you have the correct examination in front of you.</li>
    <li>No pencil cases allowed; bring only the writing materials you need into the examination room.</li>
    <li>Write your name clearly in the space above when directed to do so.</li>
    <li>At the conclusion of your examination please refrain from speaking until you are outside the exam room as there may still be other examinations still in progress.</li>
    <li>Students are reminded that they are not permitted to leave the examination room more than 30 mins early.</li>
  </ul>

  <div class="a head special" style="left:56.64pt; top:717.4pt">Special instructions:</div>
  <div class="a special" style="left:70.92pt; top:731.2pt">
    <span>• </span><span style="text-decoration:underline;
      text-decoration-thickness:0.6pt; text-underline-offset:1.6pt">
      CALCULATOR USE IS ALLOWED FOR THIS EXAM.</span>
  </div>

</div></body></html>
"""


def build_cover(version: str | None = None, out: Path = OUT) -> Path:
    """生成两页封面；version 为 A–G 时，在英文首页标题末尾标注版本。"""
    if version is not None and version not in "ABCDEFG":
        raise ValueError("version 必须是 A–G 中的单个字母，或 None")
    if not MID.exists():
        raise FileNotFoundError(f"缺少期中封面: {MID}")
    if not LOGO.exists():
        raise FileNotFoundError(f"缺少校徽锁版图: {LOGO}")

    tmpdir = Path(tempfile.mkdtemp(prefix="cover_"))
    (tmpdir / "cover_logo.jpg").write_bytes(LOGO.read_bytes())
    html = tmpdir / "cover_p1.html"
    p1 = tmpdir / "cover_p1.pdf"
    page1_html = PAGE1_HTML
    if version:
        page1_html = page1_html.replace(
            "AP Business &amp; Finance</div>",
            f"AP Business &amp; Finance ({version})</div>",
            1,
        )
    html.write_text(page1_html, encoding="utf-8")
    subprocess.run(
        ["uv", "run", "--with", "weasyprint", "weasyprint", str(html), str(p1)],
        check=True,
    )

    mid = PdfReader(str(MID))
    new = PdfReader(str(p1))
    w = PdfWriter()
    w.add_page(new.pages[0])   # 重排后的英文封面
    w.add_page(mid.pages[1])   # 中文考生须知 + 诚信考试承诺书（原样复用）
    with open(out, "wb") as f:
        w.write(f)
    print(f"已生成: {out.name}（2 页{'' if version is None else f'，Version {version}'}）")
    return out


def main() -> int:
    try:
        build_cover()
    except FileNotFoundError as exc:
        print(exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
