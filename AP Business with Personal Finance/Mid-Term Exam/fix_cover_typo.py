#!/usr/bin/env python3
"""修正封面第 2 页（中文考生常规要求）的错别字：

    考试期间教室里所有与考试关的物品放到储物柜
                        ^^ 缺字
    考试期间教室里所有与考试无关的物品放到储物柜

第 2 页在四份封面里是同一页（Unit 3 的 make_cover.py 直接复用
Cover.original.pdf 的第 2 页），所以改一处源文件即可覆盖全部：

    Mid-Term Exam/Cover.original.pdf          ← 源文件，make_cover.py 读它
    Mid-Term Exam/Cover.pdf
    Unit 3 Exam (3.3-3.9)/Cover — Quiz 3.pdf
    Unit 3 Exam (3.3-3.9)/Cover — Unit 3 Monthly Exam (superseded by Quiz 3).pdf

做法：直接改内容流里的字形指令。插入「无」(CID 0x3AAC) 后，为保持
每行 38 字的对齐，把原行尾的「在」挪到下一行行首，行宽与页边距不变。

用法:
    uv run --with pypdf python fix_cover_typo.py            # 修正全部
    uv run --with pypdf python fix_cover_typo.py --dry-run  # 只检查
"""
from __future__ import annotations

import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject

HERE = Path(__file__).resolve().parent
TARGETS = [
    HERE / "Cover.original.pdf",
    HERE / "Cover.pdf",
    HERE.parent / "Unit 3 Exam (3.3-3.9)" / "Cover — Quiz 3.pdf",
    HERE.parent / "Unit 3 Exam (3.3-3.9)"
    / "Cover — Unit 3 Monthly Exam (superseded by Quiz 3).pdf",
]
PAGE_INDEX = 1          # 中文考生须知页

# 1) 「关」前面插入「无」——「无关」是「无」+「关」，不是「关」+「无」
#    锚点 = 「试」(0x60A1) 后接「关」(0x263F)
A_INS = b"<60A1>Tj 240 -0 TD<263F>Tj"
A_INS_NEW = b"<60A1>Tj 240 -0 TD<3AAC>Tj 240 -0 TD<263F>Tj"
# 2) 行尾的「在」从第 1 行移除
A_TAIL = b"<487C>Tj 240 -0 TD<2BF4>Tj\nET"
A_TAIL_NEW = b"<487C>Tj\nET"
# 3) 挪到第 2 行行首
A_HEAD = b"0.05 0 0 -0.05 80.64 133.49 Tm\r<2BFC>Tj"
A_HEAD_NEW = b"0.05 0 0 -0.05 80.64 133.49 Tm\r<2BF4>Tj 240 -0 TD<2BFC>Tj"

EDITS = [(A_INS, A_INS_NEW), (A_TAIL, A_TAIL_NEW), (A_HEAD, A_HEAD_NEW)]


def patch(path: Path, dry: bool) -> bool:
    if not path.exists():
        print(f"  跳过（不存在）: {path.name}")
        return False
    reader = PdfReader(str(path))
    page = reader.pages[PAGE_INDEX]
    data = page.get_contents().get_data()

    if "与考试无关的物品" in _text(page):
        print(f"  已是修正版，跳过: {path.name}")
        return False
    for old, _ in EDITS:
        if data.count(old) != 1:
            print(f"  ⚠ 锚点数量异常 ({data.count(old)})，跳过: {path.name}")
            return False

    new = data
    for old, repl in EDITS:
        new = new.replace(old, repl, 1)

    if dry:
        print(f"  --dry-run 可修正: {path.name}")
        return True

    stream = DecodedStreamObject()
    stream.set_data(new)
    page[NameObject("/Contents")] = stream
    writer = PdfWriter()
    writer.append(reader)
    writer.pages[PAGE_INDEX].compress_content_streams(9)
    tmp = path.with_name(path.stem + ".tmp.pdf")
    with open(tmp, "wb") as fh:
        writer.write(fh)
    tmp.replace(path)
    print(f"  ✓ 已修正: {path.name}")
    return True


def _text(page) -> str:
    return page.extract_text() or ""


def main() -> int:
    dry = "--dry-run" in sys.argv[1:]
    print("修正封面第 2 页错别字：与考试关 → 与考试无关")
    n = sum(patch(p, dry) for p in TARGETS)
    print(f"完成：{n} 份{'可修正' if dry else '已修正'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
