"""生成一致性：MAP.md / map.json 必须与 data/projects.yaml 逐字节对应。

- `--check` 通过（CI 的阻断项）；
- 产物含生成器横幅、全部已核验 id，且 map.json 的统计与数据自洽；
- 负控：手改 MAP.md 或数据后，`--check` 必须失败。
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import build_map  # noqa: E402


def run_check(cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(cwd / "tools" / "build_map.py"), "--check"],
        capture_output=True, text=True, cwd=str(cwd),
    )


@pytest.fixture()
def sandbox(tmp_path: Path) -> Path:
    """把 tools/ data/ 与已提交产物复制到临时目录，用于负控。"""
    dst = tmp_path / "repo"
    (dst / "tools").mkdir(parents=True)
    (dst / "data").mkdir()
    for name in ("build_map.py", "extract_boxes.py", "verify_sources.py"):
        shutil.copy(TOOLS / name, dst / "tools" / name)
    for name in ("projects.yaml", "box_items.json"):
        shutil.copy(ROOT / "data" / name, dst / "data" / name)
    for name in ("MAP.md", "map.json"):
        shutil.copy(ROOT / name, dst / name)
    return dst


def test_check_mode_passes():
    proc = run_check(ROOT)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_generated_files_have_banner_and_all_ids():
    doc = build_map.load()
    md = (ROOT / "MAP.md").read_text(encoding="utf-8")
    assert md.startswith(build_map.BANNER), "MAP.md 缺「禁止手改」横幅"
    for p in doc["projects"]:
        assert p["id"] in md, "MAP.md 缺条目 %s" % p["id"]


def test_map_json_matches_data():
    doc = build_map.load()
    payload = json.loads((ROOT / "map.json").read_text(encoding="utf-8"))
    assert payload["data_sha256"] == build_map.sha256_path(str(ROOT / "data" / "projects.yaml"))
    assert payload["counts"]["entries"] == len(doc["projects"])
    assert payload["counts"]["verified"] == sum(
        1 for p in doc["projects"] if p["status"] == "verified")
    assert payload["counts"]["official_109"] == 109
    assert sum(payload["counts"]["by_category"].values()) == payload["counts"]["verified"]
    assert sum(payload["counts"]["by_maturity"].values()) == payload["counts"]["verified"]
    assert sum(payload["counts"]["by_capability_gap"].values()) == payload["counts"]["verified"]


def test_generation_is_deterministic():
    doc = build_map.load()
    sha = build_map.sha256_path(str(ROOT / "data" / "projects.yaml"))
    first = build_map.render_md(doc, sha)
    second = build_map.render_md(doc, sha)
    assert first == second
    assert first == (ROOT / "MAP.md").read_text(encoding="utf-8")


def test_hand_edited_map_is_rejected(sandbox: Path):
    md = sandbox / "MAP.md"
    md.write_text(md.read_text(encoding="utf-8").replace("高端新材料", "手改过的名字"),
                  encoding="utf-8")
    proc = run_check(sandbox)
    assert proc.returncode == 1, "手改 MAP.md 后 --check 必须失败"
    assert "MAP.md" in proc.stderr


def test_data_change_without_regeneration_is_rejected(sandbox: Path):
    data = sandbox / "data" / "projects.yaml"
    text = data.read_text(encoding="utf-8").replace("maturity: tool", "maturity: protocol", 1)
    data.write_text(text, encoding="utf-8")
    proc = run_check(sandbox)
    assert proc.returncode == 1, "改了数据却没重跑生成器时 --check 必须失败"


def test_broken_data_fails_validation(sandbox: Path):
    data = sandbox / "data" / "projects.yaml"
    text = data.read_text(encoding="utf-8").replace("status: verified", "status: verified\n  bogus_field: 1", 1)
    data.write_text(text, encoding="utf-8")
    proc = run_check(sandbox)
    assert proc.returncode == 2, "结构非法时应以退出码 2 失败"
