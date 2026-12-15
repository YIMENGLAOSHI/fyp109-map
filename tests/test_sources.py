"""来源字段完整性与官方文本对账。

- 每条条目都必须带 official_source / source_date / source_type / source_locator；
- 条目标题与定位必须与 data/box_items.json（官方 PDF 抽取回执）逐字一致；
- 回执必须记录官方 PDF 的 URL 与 sha256，否则「已核验」无从复算。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import verify_sources  # noqa: E402

SOURCE_TYPES = {"规划原文", "部委解读", "媒体转述"}
DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
SHA_RE = re.compile(r"^[a-f0-9]{64}$")


@pytest.fixture(scope="module")
def doc():
    return verify_sources.load_yaml()


@pytest.fixture(scope="module")
def receipt():
    return verify_sources.load_receipt()


def test_source_fields_complete(doc):
    problems = []
    for p in doc["projects"]:
        for field in ("official_source", "source_date", "source_type", "source_locator"):
            if not str(p.get(field, "")).strip():
                problems.append("%s 缺 %s" % (p["id"], field))
        if not DATE_RE.match(str(p["source_date"])):
            problems.append("%s source_date 格式非法：%s" % (p["id"], p["source_date"]))
        if p["source_type"] not in SOURCE_TYPES:
            problems.append("%s source_type 非法：%s" % (p["id"], p["source_type"]))
        if not str(p["official_source"]).startswith(("http://", "https://")):
            problems.append("%s official_source 不是链接" % p["id"])
    assert not problems, "\n".join(problems)


def test_official_source_registered_in_catalog(doc):
    urls = {s["url"] for s in doc["sources"]}
    for p in doc["projects"]:
        assert p["official_source"] in urls, "%s 的来源未登记在 sources 清单" % p["id"]


def test_catalog_entries_have_date_and_type(doc):
    for s in doc["sources"]:
        assert DATE_RE.match(str(s["date"])), "%s 日期格式非法" % s["id"]
        assert s["type"] in SOURCE_TYPES, "%s 类型非法" % s["id"]
        assert str(s["url"]).startswith(("http://", "https://")), s["id"]


def test_titles_and_locators_match_receipt():
    problems = []
    summary = verify_sources.check(problems)
    assert not problems, "\n".join(problems)
    assert summary["entries"] == summary["receipt_items"], "条目数与回执条目数不一致"
    assert summary["verified"] == 109, "已核验条目应为 109，实际 %d" % summary["verified"]


def test_receipt_records_pdf_provenance(receipt):
    src = receipt["source"]
    assert str(src["url"]).startswith("https://"), "回执缺官方 PDF 链接"
    assert SHA_RE.match(src.get("sha256", "")), "回执缺 PDF sha256"
    assert src["type"] == "规划原文"
    assert receipt["totals"]["items"] == sum(len(b["items"]) for b in receipt["boxes"])


def test_receipt_boxes_are_sequential(receipt):
    for box in receipt["boxes"]:
        nos = [item["no"] for item in box["items"]]
        assert nos == ["%02d" % (i + 1) for i in range(len(nos))], \
            "专栏 %d 编号不连续：%s" % (box["box"], nos)


def test_tampered_title_is_caught(tmp_path):
    """负控：改掉一条标题后，来源核验必须报错。"""
    import yaml

    doc = verify_sources.load_yaml()
    doc["projects"][0]["title"] = "不存在的条目"
    bad = tmp_path / "projects.yaml"
    with open(bad, "w", encoding="utf-8") as f:
        yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False)

    problems = []
    verify_sources.check(problems, data_path=str(bad))
    assert problems, "标题被篡改后核验应当失败"
