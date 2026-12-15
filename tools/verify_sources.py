#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""核验 data/projects.yaml 的每条条目是否与官方文本抽取回执 data/box_items.json 对得上。

两级核验：
  1. 离线（默认 / --check）：yaml 的 source_locator + title 必须与回执中的专栏条目逐字一致，
     且回执中的每个编号条目都必须在 yaml 中出现（不多不少）。
  2. 可选（--pdf）：用 tools/extract_boxes.py 从官方 PDF 重新抽取，与回执逐字节比对，
     并报告 PDF sha256 是否与回执记录一致（PDF 不入库，需自行按 URL 下载）。

用法：
  python3 tools/verify_sources.py --check
  python3 tools/verify_sources.py --pdf /path/to/fyp15.pdf
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extract_boxes  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "projects.yaml")
RECEIPT = os.path.join(ROOT, "data", "box_items.json")
LOC_RE = re.compile(r"^专栏(\d+)-(\d{2})$")


def load_yaml(path: str = DATA) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_receipt(path: str = RECEIPT) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check(problems: list, data_path: str = DATA, receipt_path: str = RECEIPT) -> dict:
    doc = load_yaml(data_path)
    receipt = load_receipt(receipt_path)
    index = {}
    for box in receipt["boxes"]:
        for item in box["items"]:
            index["专栏%d-%s" % (box["box"], item["no"])] = item["title"]

    seen = set()
    for p in doc["projects"]:
        loc = str(p.get("source_locator", ""))
        m = LOC_RE.match(loc)
        if not m:
            problems.append("%s source_locator 格式非法：%s" % (p["id"], loc))
            continue
        if loc in seen:
            problems.append("%s source_locator 重复：%s" % (p["id"], loc))
        seen.add(loc)
        want = index.get(loc)
        if want is None:
            problems.append("%s 的 %s 不在回执中" % (p["id"], loc))
        elif want != p["title"]:
            problems.append("%s 标题与回执不一致：yaml=%r 回执=%r" % (p["id"], p["title"], want))
        if p["official_source"] != receipt["source"]["url"]:
            problems.append("%s official_source 与回执来源 URL 不一致" % p["id"])

    missing = sorted(set(index) - seen)
    if missing:
        problems.append("回执中有 %d 条编号条目未出现在 yaml：%s" % (len(missing), missing[:10]))

    verified = sum(1 for p in doc["projects"] if p["status"] == "verified")
    return {
        "entries": len(doc["projects"]),
        "receipt_items": len(index),
        "verified": verified,
        "unverified": len(doc["projects"]) - verified,
        "receipt_source_sha256": receipt["source"].get("sha256", ""),
    }


def check_pdf(pdf: str, problems: list) -> dict:
    fresh = extract_boxes.build(pdf)
    with open(RECEIPT, encoding="utf-8") as f:
        committed = json.load(f)
    if fresh["source"]["sha256"] != committed["source"]["sha256"]:
        problems.append("PDF sha256 与回执不一致：%s ≠ %s"
                        % (fresh["source"]["sha256"], committed["source"]["sha256"]))
    if fresh["boxes"] != committed["boxes"]:
        problems.append("重新抽取的专栏条目与 data/box_items.json 不一致（pdftotext 版本差异或回执被改动）")
    return {"pdf_sha256": fresh["source"]["sha256"], "boxes": fresh["totals"]["boxes"],
            "items": fresh["totals"]["items"]}


def main() -> int:
    ap = argparse.ArgumentParser(description="条目来源核验")
    ap.add_argument("--check", action="store_true", help="离线核验 yaml ↔ 回执（默认行为）")
    ap.add_argument("--pdf", help="可选：用官方 PDF 重新抽取并比对回执")
    args = ap.parse_args()

    problems = []
    summary = check(problems)
    if args.pdf:
        summary["pdf"] = check_pdf(args.pdf, problems)

    if problems:
        print("来源核验未通过：", file=sys.stderr)
        for line in problems:
            print("  - %s" % line, file=sys.stderr)
        return 1
    print(json.dumps({"ok": True, **summary}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
