#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/projects.yaml 生成 MAP.md 与 map.json。

- 表体一律由本脚本生成，禁止手改；改数据只改 data/projects.yaml，然后重跑本脚本。
- `--check`：重新生成并与已提交文件逐字节比对，不一致退出码 1（CI 用）。
- 生成前先做结构校验：必填字段、词表枚举、id 唯一、各方面已核验数必须等于官方计数。

用法：
  python3 tools/build_map.py            # 写 MAP.md / map.json
  python3 tools/build_map.py --check    # 只校验已提交产物是否与数据一致
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "projects.yaml")
MAP_MD = os.path.join(ROOT, "MAP.md")
MAP_JSON = os.path.join(ROOT, "map.json")

REQUIRED = [
    "id", "title", "official_source", "source_date", "source_type",
    "category", "capability_gap", "related_repos", "maturity",
    "evidence_grade", "status",
]
OPTIONAL = ["source_locator", "box", "notes"]
TOP_LEVEL = ["schema_version", "title", "note", "sources", "categories", "vocabularies", "projects"]
SOURCE_TYPES = {"规划原文", "部委解读", "媒体转述"}
ID_RE = re.compile(r"^FYP15-B\d{2}-\d{2}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
URL_RE = re.compile(r"^https?://\S+$")
REPO_RE = re.compile(r"^yimeng2026/[A-Za-z0-9._-]+$")

BANNER = "<!-- 本文件由 tools/build_map.py 生成，禁止手改；改数据请改 data/projects.yaml 后重跑生成器 -->"


class DataError(Exception):
    pass


def sha256_path(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load(path: str = DATA) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def validate(doc: dict) -> None:
    """结构校验；任何一条不满足即抛 DataError（生成与测试共用）。"""
    for key in ("schema_version", "sources", "categories", "vocabularies", "projects"):
        if key not in doc:
            raise DataError("data/projects.yaml 缺顶层键 %s" % key)
    unknown_top = sorted(set(doc) - set(TOP_LEVEL))
    if unknown_top:
        raise DataError("顶层出现未登记的键：%s" % unknown_top)
    vocab = doc["vocabularies"]
    for key in ("maturity", "capability_gap", "evidence_grade", "status"):
        if key not in vocab or not vocab[key]:
            raise DataError("vocabularies 缺 %s" % key)
    source_urls = {s["url"] for s in doc["sources"]}
    cat_names = {c["name"] for c in doc["categories"]}
    projects = doc["projects"]
    if not projects:
        raise DataError("projects 为空")

    seen = set()
    for p in projects:
        pid = p.get("id", "<缺 id>")
        for field in REQUIRED:
            if field not in p:
                raise DataError("%s 缺必填字段 %s" % (pid, field))
        unknown = sorted(set(p) - set(REQUIRED) - set(OPTIONAL))
        if unknown:
            raise DataError("%s 出现未登记字段：%s" % (pid, unknown))
        if not ID_RE.match(p["id"]):
            raise DataError("%s id 格式不符 FYP15-Bnn-nn" % pid)
        if p["id"] in seen:
            raise DataError("%s id 重复" % pid)
        seen.add(p["id"])
        if not str(p["title"]).strip():
            raise DataError("%s title 为空" % pid)
        if not URL_RE.match(str(p["official_source"])):
            raise DataError("%s official_source 不是 http(s) 链接" % pid)
        if p["official_source"] not in source_urls:
            raise DataError("%s official_source 未登记在 sources 清单" % pid)
        if not DATE_RE.match(str(p["source_date"])):
            raise DataError("%s source_date 格式应为 YYYY-MM 或 YYYY-MM-DD" % pid)
        if p["source_type"] not in SOURCE_TYPES:
            raise DataError("%s source_type 不在 %s 内" % (pid, sorted(SOURCE_TYPES)))
        if not re.match(r"^专栏\d+-\d{2}$", str(p.get("source_locator", ""))):
            raise DataError("%s source_locator 格式应为 专栏n-nn" % pid)
        if p["maturity"] not in vocab["maturity"]:
            raise DataError("%s maturity 非法：%s" % (pid, p["maturity"]))
        if p["capability_gap"] not in vocab["capability_gap"]:
            raise DataError("%s capability_gap 非法：%s" % (pid, p["capability_gap"]))
        if p["evidence_grade"] not in vocab["evidence_grade"]:
            raise DataError("%s evidence_grade 非法：%s" % (pid, p["evidence_grade"]))
        if p["status"] not in vocab["status"]:
            raise DataError("%s status 非法：%s" % (pid, p["status"]))
        if not isinstance(p["related_repos"], list):
            raise DataError("%s related_repos 必须是列表" % pid)
        for repo in p["related_repos"]:
            if not REPO_RE.match(str(repo)):
                raise DataError("%s related_repos 项格式非法：%s" % (pid, repo))
        if p["status"] == "verified":
            if p["category"] not in cat_names:
                raise DataError("%s 已核验条目必须落在已登记的方面内" % pid)
            if p["evidence_grade"] == "generated":
                raise DataError("%s 已核验条目不得停留在 generated" % pid)
        else:
            if p["category"] is not None:
                raise DataError("%s 未核验条目不应声明方面归属" % pid)
            if p["evidence_grade"] != "generated":
                raise DataError("%s 未核验条目的证据等级只能是 generated" % pid)
            if not str(p.get("notes", "")).strip():
                raise DataError("%s 未核验条目必须写明 notes（为什么待核）" % pid)
        if p["maturity"] == "none" and p["related_repos"]:
            raise DataError("%s maturity=none 不得挂 related_repos" % pid)
        if p["maturity"] != "none" and not p["related_repos"]:
            raise DataError("%s maturity≠none 必须给出 related_repos" % pid)

    for cat in doc["categories"]:
        got = sum(1 for p in projects if p["status"] == "verified" and p["category"] == cat["name"])
        if got != cat["official_count"]:
            raise DataError(
                "方面「%s」已核验 %d 条，官方计数 %d 条" % (cat["name"], got, cat["official_count"])
            )
    total = sum(c["official_count"] for c in doc["categories"])
    if total != 109:
        raise DataError("官方计数合计 %d ≠ 109" % total)


def _cell(text) -> str:
    """Markdown 表格单元格：转义竖线，None 显示为破折号。"""
    if text is None or str(text).strip() == "":
        return "—"
    return str(text).replace("|", "\\|")


def _links(repos: list) -> str:
    if not repos:
        return "—"
    return "、".join("[%s](https://github.com/%s)" % (_cell(r.split("/", 1)[1]), r) for r in repos)


def _row(p: dict) -> str:
    return "| %s | %s | %s | %s | %s | %s | %s | %s |" % (
        _cell(p["id"]), _cell(p["title"]), _cell(p.get("box")), p["maturity"], p["capability_gap"],
        _links(p["related_repos"]), _cell(p["source_locator"]), p["status"],
    )


TABLE_HEAD = "| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |\n|---|---|---|---|---|---|---|---|"


def render_md(doc: dict, data_sha: str) -> str:
    projects = doc["projects"]
    verified = [p for p in projects if p["status"] == "verified"]
    unverified = [p for p in projects if p["status"] != "verified"]
    vocab = doc["vocabularies"]
    L = [BANNER, "", "# “十五五”规划 109 项重大工程 · 战略地图（自动生成）", "",
         "由 `tools/build_map.py` 从 `data/projects.yaml` 生成；表体禁止手改。",
         "核验回执：`data/box_items.json`（官方 PDF 的 sha256 + 专栏条目抽取）。",
         "来源分级、计数口径与边界见 [`docs/METHOD.md`](docs/METHOD.md)；分工判断见 [`docs/STRATEGY.md`](docs/STRATEGY.md)。",
         "", "数据源 sha256：`%s`" % data_sha, "",
         "## 1. 统计摘要", "",
         "| 项 | 值 |", "|---|---|",
         "| 官方计数（6 方面） | %d |" % sum(c["official_count"] for c in doc["categories"]),
         "| 本仓已核验（verified） | %d |" % len(verified),
         "| 未核验（unverified，不计入 109） | %d |" % len(unverified),
         "| 条目总数（《纲要》终稿专栏 2–23 编号条目） | %d |" % len(projects),
         "", "## 2. 来源清单", "",
         "| id | 标题 | 发布方 | 日期 | 类型 | 链接 |", "|---|---|---|---|---|---|"]
    for s in doc["sources"]:
        L.append("| %s | %s | %s | %s | %s | [链接](%s) |" % (
            _cell(s["id"]), _cell(s["title"]), _cell(s.get("publisher")),
            _cell(s["date"]), _cell(s["type"]), s["url"]))

    L += ["", "## 3. 按方面分组（官方 6 方面）", ""]
    for cat in doc["categories"]:
        rows = [p for p in verified if p["category"] == cat["name"]]
        L += ["### 3.%d %s（官方 %d / 已核 %d）" % (
            doc["categories"].index(cat) + 1, cat["name"], cat["official_count"], len(rows)), ""]
        if cat.get("note"):
            L += ["> %s" % cat["note"], ""]
        L += [TABLE_HEAD]
        L += [_row(p) for p in rows]
        L.append("")

    L += ["## 4. 按成熟度分组（仅已核验 109 项）", ""]
    for key, desc in vocab["maturity"].items():
        rows = [p for p in verified if p["maturity"] == key]
        if not rows:
            continue
        L += ["### %s（%d）· %s" % (key, len(rows), desc), "", TABLE_HEAD]
        L += [_row(p) for p in rows]
        L.append("")

    L += ["## 5. 按能力缺口分组（仅已核验 109 项）", ""]
    for key, desc in vocab["capability_gap"].items():
        rows = [p for p in verified if p["capability_gap"] == key]
        if not rows:
            continue
        L += ["### %s（%d）· %s" % (key, len(rows), desc), "", TABLE_HEAD]
        L += [_row(p) for p in rows]
        L.append("")

    L += ["## 6. 未核验条目（%d，不计入 109）" % len(unverified), "",
          "条目存在于《纲要》终稿专栏，但未在官方 109 项枚举中找到位置；是否计入 109 待核。", "",
          "| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |", "|---|---|---|---|---|---|---|---|"]
    L += [_row(p) for p in unverified]
    L.append("")

    noted = [p for p in projects if str(p.get("notes", "")).strip()]
    L += ["## 7. 条目备注（%d）" % len(noted), "", "| id | 备注 |", "|---|---|"]
    L += ["| %s | %s |" % (p["id"], str(p["notes"]).replace("|", "\\|")) for p in noted]
    L.append("")

    L += ["## 8. 词表", "", "| 字段 | 取值 | 含义 |", "|---|---|---|"]
    for field in ("maturity", "capability_gap", "evidence_grade", "status"):
        for key, desc in vocab[field].items():
            L.append("| %s | %s | %s |" % (field, _cell(key), _cell(desc)))
    L += ["", "## 9. 复现命令", "",
          "```bash",
          "python3 tools/build_map.py --check          # 校验已提交产物与数据一致（CI）",
          "python3 tools/verify_sources.py --check     # 条目标题与定位对照 data/box_items.json",
          "python3 tools/verify_sources.py --pdf /path/to/fyp15.pdf   # 可选：从官方 PDF 重抽并比对回执",
          "python3 -m pytest -q",
          "```", ""]
    return "\n".join(L)


def build_json(doc: dict, data_sha: str) -> dict:
    projects = doc["projects"]
    verified = [p for p in projects if p["status"] == "verified"]
    unverified = [p for p in projects if p["status"] != "verified"]
    return {
        "schema_version": doc["schema_version"],
        "generator": "tools/build_map.py",
        "data_sha256": data_sha,
        "counts": {
            "entries": len(projects),
            "verified": len(verified),
            "unverified": len(unverified),
            "official_109": sum(c["official_count"] for c in doc["categories"]),
            "by_category": {c["name"]: sum(1 for p in verified if p["category"] == c["name"])
                            for c in doc["categories"]},
            "by_maturity": {k: sum(1 for p in verified if p["maturity"] == k)
                            for k in doc["vocabularies"]["maturity"]},
            "by_capability_gap": {k: sum(1 for p in verified if p["capability_gap"] == k)
                                  for k in doc["vocabularies"]["capability_gap"]},
        },
        "sources": doc["sources"],
        "categories": doc["categories"],
        "vocabularies": doc["vocabularies"],
        "projects": projects,
    }


def render_json(payload: dict) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="生成 MAP.md 与 map.json")
    ap.add_argument("--data", default=DATA)
    ap.add_argument("--check", action="store_true", help="只校验已提交产物是否与数据一致")
    args = ap.parse_args()

    doc = load(args.data)
    try:
        validate(doc)
    except DataError as exc:
        print("数据校验失败：%s" % exc, file=sys.stderr)
        return 2

    data_sha = sha256_path(args.data)
    md = render_md(doc, data_sha)
    js = render_json(build_json(doc, data_sha))

    if args.check:
        bad = []
        for path, want in ((MAP_MD, md), (MAP_JSON, js)):
            if not os.path.exists(path):
                bad.append("%s 不存在" % os.path.relpath(path, ROOT))
                continue
            with open(path, encoding="utf-8") as f:
                got = f.read()
            if got != want:
                bad.append("%s 与数据不一致（请重跑 python3 tools/build_map.py）"
                           % os.path.relpath(path, ROOT))
        if bad:
            print("\n".join(bad), file=sys.stderr)
            return 1
        print("生成一致性 OK（MAP.md / map.json 与 data/projects.yaml 一致）")
        return 0

    with open(MAP_MD, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    with open(MAP_JSON, "w", encoding="utf-8", newline="\n") as f:
        f.write(js)
    verified = sum(1 for p in doc["projects"] if p["status"] == "verified")
    print(json.dumps({"MAP.md": len(md), "map.json": len(js),
                      "entries": len(doc["projects"]), "verified": verified},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
