# fyp109-map · 「十五五」规划 109 项重大工程战略地图

> [!NOTE]
> **📌 仓库状态** · 🟢 新建（首个提交） · `Python` · **门户与治理**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

把「十五五」规划 109 项重大工程做成**逐条可核验**的条目地图：每条都能回到官方文本的专栏与条目号，再挂上本团队的能力缺口与关联仓。

**109 条已核验 · 13 条待核（不计入 109） · 122 条终稿专栏条目 · 0 条编造**

[生成地图 MAP.md](MAP.md) · [方法与核验](docs/METHOD.md) · [五个分工层](docs/STRATEGY.md) · [预注册](prereg/0001-map-scope.md)

## 为什么存在

规划文本给的是方向与投资，团队要回答的是「**这件事我们能占哪个分工位置**」。回答之前必须先有一张不掺水的底图：

- 109 项到底包含哪些条目（不是媒体转述的二手清单）；
- 每条的官方出处是什么、属于哪个方面；
- 本团队在哪些条目上有资产、缺什么。

本仓只做这张底图与核验工具，**不解读政策、不评估成效、不写任何投资额或规模数字**。

## 交付物

| # | 交付物 | 文件 |
|---|---|---|
| ① | 条目数据源（人工维护的唯一事实源） | [`data/projects.yaml`](data/projects.yaml) |
| ② | 官方文本抽取回执（PDF sha256 + 23 专栏 / 122 条） | [`data/box_items.json`](data/box_items.json) |
| ③ | 生成器：数据 → `MAP.md` + `map.json`（`--check` 校验一致性） | [`tools/build_map.py`](tools/build_map.py) |
| ④ | 来源核验器：条目 ↔ 回执逐字比对（可选从 PDF 重抽） | [`tools/verify_sources.py`](tools/verify_sources.py) |
| ⑤ | 抽取器：官方 PDF → 回执 | [`tools/extract_boxes.py`](tools/extract_boxes.py) |
| ⑥ | 方法、证据分级与稀缺性矩阵 | [`docs/METHOD.md`](docs/METHOD.md) |
| ⑦ | 五个可占据的关键分工层 | [`docs/STRATEGY.md`](docs/STRATEGY.md) |
| ⑧ | 预注册（纳入判据、计数口径、字段词表） | [`prereg/0001-map-scope.md`](prereg/0001-map-scope.md) |
| ⑨ | 生成产物（**禁止手改**） | [`MAP.md`](MAP.md) · [`map.json`](map.json) |

## 目录说明

| 目录 | 用途 |
|---|---|
| `data/` | `projects.yaml` 数据源、`box_items.json` 抽取回执、`team_repos.json` 团队仓快照 |
| `tools/` | 生成器、抽取器、来源核验器（生成与核验的唯一入口） |
| `docs/` | 方法与核验、战略分工 |
| `prereg/` | 预注册：判据先于数据写定 |
| `tests/` | 结构、来源、生成一致性、令牌扫描 |
| `.github/` | CI 与 Dependabot |

## 口径与边界（先读）

- **109 的口径**：官方计数 6 方面 109 项（28/23/9/25/18/6）；逐条枚举取自官方图解（媒体转述级），条目标题与定位取自《纲要》终稿全文 PDF（规划原文）。
- **13 条待核**：终稿工程专栏共 122 条编号条目，与官方 109 项差 13 条（专栏 10 全部 6 条、专栏 18 全部 4 条、专栏 11 第 01–03 条）。它们**不计入 109**，只登记存在与待核理由，对账过程见 [`docs/METHOD.md` §3.2](docs/METHOD.md)。
- **证据等级上限 `executed`**：核验回执是自算产物、无外部 attestation，按 `evidence-schema` 不变量 4 不得标 `machine_checked`。
- **不写数字**：投资额、规模、进度、成效一律不写（官方文本里有也不写）。
- **不越界**：`related_repos` 只表示资产相邻，不表示我们参与或审计了某项工程；审计钩子是「若出现该类宣称则触发」，不是「已发现」。
- **成熟度与缺口是自评**，存在乐观偏差。

## 复现命令

```bash
python3 -m pip install -r requirements.txt -r requirements-dev.txt

python3 tools/verify_sources.py --check      # 条目 ↔ 回执逐字比对（离线）
python3 tools/build_map.py --check           # MAP.md / map.json 与数据一致（CI 阻断项）
python3 -m pytest -q                         # 结构 / 来源 / 生成一致性 / 令牌扫描

# 可选：自行下载官方 PDF（约 11 MB，不入库）后重抽并比对回执
python3 tools/verify_sources.py --pdf /path/to/fyp15.pdf
```

## 验证状态

| 项目 | 状态 | 证据 |
|---|---|---|
| 官方 PDF 下载与 sha256 | 已验证 | `data/box_items.json`（`sha256=29b3c707…`，140 页） |
| 23 专栏 / 122 条抽取 | 已验证 | `verify_sources.py --pdf` 重抽与回执一致 |
| 条目标题与定位逐字一致 | 已验证 | `verify_sources.py --check` + `tests/test_sources.py` |
| 各方面已核验数 == 官方计数 | 已验证 | 生成器校验 + `tests/test_schema.py` |
| 109 项的逐条枚举 | 已核到图解（媒体转述级） | 官方图解 7 张；**官方逐条文本清单待核** |
| 13 条差额是否计入 109 | **待核** | `docs/METHOD.md` §3.2 |
| 生成一致性（禁止手改） | 已验证 | `build_map.py --check` + `tests/test_build_map.py` |
| `related_repos` 指向真实且非空的仓 | 已验证（2026-12-15 快照） | `data/team_repos.json` + `tests/test_schema.py` |
| 令牌扫描 | 已验证 | `tests/test_no_secrets.py` |
| GitHub Actions 实跑 | **未验证** | 本次为本地运行；CI 首次运行结论以 Actions 页面为准 |

## 许可证

双许可：文档与数据编排按 [CC BY 4.0](LICENSE)，代码按 MIT。政策文本本身不属于本仓许可范围，详见 [NOTICE.md](NOTICE.md)。

## 🔗 关联项目

| 项目 | 关系 |
|---|---|
| [evidence-schema](https://github.com/YIMENGLAOSHI/evidence-schema) | 五级证据量表与快照格式（本仓证据分级的口径来源） |
| [ria-lint](https://github.com/YIMENGLAOSHI/ria-lint) | 判据 lint 与可复算回执 |
| [garden-index](https://github.com/YIMENGLAOSHI/garden-index) | 全花园目录 |
| [garden-registry](https://github.com/YIMENGLAOSHI/garden-registry) | 运营登记与可开工判定 |
| [garden-pipeline](https://github.com/YIMENGLAOSHI/garden-pipeline) | 预注册→实验→零模型→五态→登记→元审计的公共底座 |

**完整目录**：[garden-index](https://github.com/YIMENGLAOSHI/garden-index)
