#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从《十五五》规划纲要官方 PDF 的文本层抽取「专栏」与编号条目，落成 data/box_items.json。

只做确定性抽取，不解释、不改写条目标题：
  pdftotext -layout → 逐行解析 → 用「编号必须从 01 起连续递增」界定每个专栏的边界。

用法：
  python3 tools/extract_boxes.py --pdf /path/to/fyp15.pdf --out data/box_items.json

PDF 本身不入库（约 11 MB），本脚本只把「专栏号 / 专栏名 / 条目号 / 条目名 / PDF 页码」
与 PDF 的 sha256 落盘，作为 tools/verify_sources.py 的核验回执。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys

PARSER_VERSION = "1.0.0"

SOURCE = {
    "id": "fyp15-outline-ndrc",
    "title": "中华人民共和国国民经济和社会发展第十五个五年规划纲要",
    "publisher": "国家发展和改革委员会（全文 PDF）",
    "url": "https://www.ndrc.gov.cn/fggz/fzzlgh/gjfzgh/202603/U020260317369114704096.pdf",
    "date": "2026-03",
    "type": "规划原文",
}

BOX_RE = re.compile(r"^\s*专栏\s*(\d+)\s+(\S.*?)\s*$")
ITEM_RE = re.compile(r"^(\s{0,12})(\d{2})(\s{2,})(\S.*?)\s*$")
# 专栏边界：遇到章/节/篇标题、下一专栏、附表/附录/图注即结束当前专栏
STOP_RE = re.compile(r"^\s*(?:第[一二三四五六七八九十百]+[章节篇]|专栏\s*\d+|附表|附录|图\s*\d)")
MAX_TITLE_LEN = 40


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_to_text(path: str) -> str:
    try:
        proc = subprocess.run(
            ["pdftotext", "-layout", path, "-"],
            capture_output=True,
            check=True,
        )
    except FileNotFoundError:
        raise SystemExit("未找到 pdftotext（poppler-utils），无法抽取 PDF 文本层")
    except subprocess.CalledProcessError as exc:
        raise SystemExit("pdftotext 失败：%s" % exc.stderr.decode("utf-8", "replace")[:200])
    return proc.stdout.decode("utf-8", "replace")


def parse(text: str) -> list:
    boxes, cur, expect = [], None, 1
    page = 1
    for raw in text.split("\n"):
        line = raw.rstrip()
        if "\f" in line:  # pdftotext 用换页符分页
            page += line.count("\f")
            line = line.replace("\f", "")
        m = BOX_RE.match(line)
        if m:
            cur = {
                "box": int(m.group(1)),
                "title": m.group(2).strip(),
                "pdf_page": page,
                "items": [],
            }
            boxes.append(cur)
            expect = 1
            continue
        if cur is None:
            continue
        if STOP_RE.match(line):
            cur = None
            continue
        mm = ITEM_RE.match(line)
        if not mm:
            continue
        no, title = mm.group(2), mm.group(4).strip()
        if no != "%02d" % expect or len(title) > MAX_TITLE_LEN:
            # 编号不连续 → 视为离开当前专栏（例如附录名录表），不收
            cur = None
            continue
        cur["items"].append({"no": no, "title": title, "pdf_page": page})
        expect += 1
    return boxes


def build(pdf_path: str) -> dict:
    boxes = parse(pdf_to_text(pdf_path))
    project_boxes = [b for b in boxes if b["items"]]
    return {
        "schema_version": "1.0.0",
        "source": dict(SOURCE, sha256=sha256_file(pdf_path), bytes=len(open(pdf_path, "rb").read())),
        "extractor": {
            "tool": "tools/extract_boxes.py",
            "parser_version": PARSER_VERSION,
            "mode": "pdftotext -layout",
            "boundary_rule": "条目编号须自 01 起连续递增；遇到章/节/篇标题、下一专栏、附表/附录/图注即结束",
        },
        "boxes": boxes,
        "totals": {
            "boxes": len(boxes),
            "boxes_with_items": len(project_boxes),
            "items": sum(len(b["items"]) for b in boxes),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="从纲要 PDF 抽取专栏条目")
    ap.add_argument("--pdf", required=True, help="纲要 PDF 本地路径（不入库）")
    ap.add_argument("--out", default="data/box_items.json")
    args = ap.parse_args()

    payload = build(args.pdf)
    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")
    t = payload["totals"]
    print(json.dumps({"out": args.out, **t}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
