"""结构与词表校验：data/projects.yaml 必须满足生成器与文档约定的全部硬约束。

与 tools/build_map.py 的 validate() 共用同一套规则；这里再补几条 validate() 不覆盖的检查
（related_repos 是否指向真实且非空的仓、官方计数是否自洽）。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_map  # noqa: E402

REQUIRED = [
    "id", "title", "official_source", "source_date", "source_type",
    "category", "capability_gap", "related_repos", "maturity",
    "evidence_grade", "status",
]


@pytest.fixture(scope="module")
def doc():
    return build_map.load()


@pytest.fixture(scope="module")
def team_repos():
    with open(ROOT / "data" / "team_repos.json", encoding="utf-8") as f:
        return {r["name"]: r for r in json.load(f)["repos"]}


def test_validate_passes(doc):
    build_map.validate(doc)


def test_every_entry_has_required_fields(doc):
    missing = [(p.get("id"), f) for p in doc["projects"] for f in REQUIRED if f not in p]
    assert not missing, "缺必填字段：%s" % missing[:5]


def test_ids_unique(doc):
    ids = [p["id"] for p in doc["projects"]]
    assert len(ids) == len(set(ids)), "id 重复"


def test_values_stay_inside_vocabularies(doc):
    vocab = doc["vocabularies"]
    for p in doc["projects"]:
        for field in ("maturity", "capability_gap", "evidence_grade", "status"):
            assert p[field] in vocab[field], "%s 的 %s=%s 不在词表内" % (p["id"], field, p[field])


def test_official_counts_sum_to_109(doc):
    total = sum(c["official_count"] for c in doc["categories"])
    assert total == 109, "官方计数合计应为 109，实际 %d" % total


def test_verified_count_matches_official_counts(doc):
    for cat in doc["categories"]:
        got = sum(1 for p in doc["projects"]
                  if p["status"] == "verified" and p["category"] == cat["name"])
        assert got == cat["official_count"], "%s：已核 %d ≠ 官方 %d" % (
            cat["name"], got, cat["official_count"])


def test_unverified_entries_explain_themselves(doc):
    for p in doc["projects"]:
        if p["status"] == "unverified":
            assert p["category"] is None, "%s 未核验条目不应声明方面" % p["id"]
            assert p["evidence_grade"] == "generated", p["id"]
            assert str(p.get("notes", "")).strip(), "%s 缺待核理由" % p["id"]


def test_maturity_and_related_repos_agree(doc):
    for p in doc["projects"]:
        if p["maturity"] == "none":
            assert not p["related_repos"], "%s maturity=none 却挂了仓" % p["id"]
        else:
            assert p["related_repos"], "%s maturity≠none 却没有关联仓" % p["id"]


def test_related_repos_exist_and_are_not_empty(doc, team_repos):
    bad = []
    for p in doc["projects"]:
        for repo in p["related_repos"]:
            name = repo.split("/", 1)[1]
            if name not in team_repos:
                bad.append("%s → %s 不在 data/team_repos.json 快照中" % (p["id"], repo))
            elif team_repos[name]["empty"]:
                bad.append("%s → %s 快照时为空仓" % (p["id"], repo))
    assert not bad, "\n".join(bad)


def test_category_ids_are_unique(doc):
    ids = [c["id"] for c in doc["categories"]]
    assert len(ids) == len(set(ids))


def test_source_ids_are_unique(doc):
    ids = [s["id"] for s in doc["sources"]]
    assert len(ids) == len(set(ids))
