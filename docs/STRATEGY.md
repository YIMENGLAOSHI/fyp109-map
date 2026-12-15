# 战略：五个可占据的关键分工层

> 本文是**判断**，不是核验结果：条目与来源的核验见 [`METHOD.md`](METHOD.md) 与 [`MAP.md`](../MAP.md)；这里的「稀缺」「可占据」均为本团队自评，存在乐观偏差。
> 数字口径：已核验 109 项中，五层合计覆盖 **37 条**（去重），其余 **72 条**本团队无对应资产。

## 0. 结论

| 层 | 一句话 | 团队线 | 核心仓 | 已映射条目 | 优先级 |
|---|---|---|---|---|---|
| L1 | 把「技术宣称」变成可复算的审计回执 | 形式化 + 药品 | evidence-schema、ria-lint、ria-instruments、drug-line、sylva-ctia、garden-imaging-audit、materials-ria-audit 等 | 15 | 立即推进 |
| L2 | 给「提升 X%」装上零模型与公开基准的准入门槛 | 材料 | garden-benchmark、garden-null-registry、garden-sim2real、garden-forecast-null、garden-matfalsify 等 | 9 | 立即推进 |
| L3 | 可复算的能源-化工 TEA/LCA 公开锚点 | 能源 | petro-* 16 仓 | 8 | 条件触发 |
| L4 | 一语义核 + 多后端 + 往返一致 + IDS 的可审计工程交付 | 建筑 | garden-openbim-adapter、ai-revit-refactored、urban-rural-cluster-sim、product-forge | 8 | 条件触发 |
| L5 | 把交付件封成可重放胶囊（横向层） | 音乐 + 通用交付 | ai-capsule、onefact、seam-audit、score-universal-ir、bloom-scores | 1 | 低成本铺开 |

六条线的落点：形式化与药品进 L1，材料进 L1+L2，能源进 L3，建筑进 L4，音乐进 L5。

> **空仓声明**：`conformance-kit`、`delivery-os`、`scholar-ip-kit` 在 2026-12-15 快照时为空仓（GitHub API 返回 404），**不计入**任何层的现有基础设施（见 `data/team_repos.json`）。

## 1. L1 · 主张审计与证据分级回执层

**是什么**：不生产技术，只生产「这条宣称能声称什么」的可复算回执——主张 → 锚点 → 判据 → 回执 → 可翻案。

**对应条目（15）**：B02-01 高端新材料、B03-03 生物制造、B03-09 脑机接口、B03-10 高端医疗器械、B07-04 数据基础设施、B08-01 人工智能、B08-04 生命科学与生物技术、B08-05 脑科学与类脑研究、B08-06 重大疾病防治与创新药研发、B16-01…B16-06 健康中国建设（6 条）。

**层内资产**：`evidence-schema`（五级量表、10 个 JSON Schema、零依赖校验 CLI）、`ria-lint`（只读、离线、零依赖的判据 lint + 可复算回执）、`ria-instruments`（已发布数字的复算脚本）、`materials-ria-audit`（材料判据 + 三个已核验案例）、`sylva-ctia` / `sylva-sfra` / `sylva-vea` / `sylva-sva` / `flora-vcell-audit` / `garden-imaging-audit`（领域审计机）、`garden-claimcheck` / `garden-baserate` / `garden-contamination` / `garden-leakcheck` / `garden-xai-falsify`（横向判据）、`drug-line`（端到端跑通预注册→快照→零模型→基线→RIA 审计）。

**为什么稀缺**：规划文本给的是方向、投资与目标，不给「宣称可核验」的判据；开源界有基准、排行榜与复现包，但缺「主张→锚点→判据→回执→可翻案」的闭环，也缺跨领域统一的证据量表。109 项里技术主张最密集的条目（AI、医疗器械、脑机接口、创新药、生物制造）恰恰是宣称最容易被越级解读的地方。

**怎么复用**：`evidence-schema` 的量表与 schema 直接做回执格式；`ria-lint` 的判据与 `verify-receipt` 做可复算性；`garden-pipeline` / `garden-stage-gate` 做流程与阶段门；`garden-null-registry` 登记负结果。**不需要新造轮子，缺的是接入真实主张与外部使用者。**

**进入判据**：每季度接入一批真实公开主张，产出可被第三方 `verify-receipt` 复算的回执。
**退出条件**：连续两个季度没有新增可核主张、也没有外部使用者 → 停止扩张，转维护。

## 2. L2 · 公开基准、零模型与仿真-实测对齐层

**是什么**：任何「提升 X%」的宣称，先过零模型与公开基准；仿真结果必须说明与实测的差距在留出条件上有多大。

**对应条目（9）**：B02-01 高端新材料、B02-02 基础零部件和元器件、B02-05 高端仪器仪表、B03-01 集成电路、B03-02 具身智能、B07-04 数据基础设施、B09-04 科技基础条件平台、B20-06 碳达峰碳中和基础能力提升、B23-06 灾害监测预报体系。

**层内资产**：`garden-benchmark`（实测分布数据格式 + 对齐协议 + 参考实现）、`garden-opendata-test`（公开数据零模型实测）、`garden-null-registry`（负结果与零模型公开登记）、`garden-sim2real`（sim-real 差距须在未参与标定的留出条件上量化）、`garden-sindy-null` / `garden-forecast-null` / `garden-opt-baseline`（代理、预测、优化三类零模型协议）、`garden-entropy-protocol` / `garden-gatekeeper`（熵源与代理模型验收）、`garden-matfalsify`（材料证伪流水线）、器件线 `garden-memristor` / `garden-vo2` / `garden-nv-char`。

**为什么稀缺**：公开基准集很多，但两件事几乎没人做——「仿真默认参数 ≠ 你的器件」的对齐协议，以及负结果/零模型的公开登记。这两件正是所有性能宣称的准入门槛；没有它们，榜单与论文里的提升数字无法判断是否越过了基线。

**怎么复用**：`garden-pipeline` 一条命令串完预注册→实验→零模型→五态→登记→元审计；`garden-templates` 提供领域模板；`garden-stage-gate` 提供「不许事后改指标」的契约层；L1 的判据可直接挂到基准结果上。

**进入判据**：每条协议至少配一份公开数据或公开基准，且能被外部团队用自己的数据重跑。
**退出条件**：协议长期只有本团队自测、无外部数据接入 → 降级为文档，不再扩张。

## 3. L3 · 能源-化工系统建模与 TEA/LCA 公开锚点层

**是什么**：把成本与碳账做成可复算的开源锚点：固定种子蒙特卡洛 + 独立低差异序列复算 + 五级证据记录。

**对应条目（8）**：B03-08 绿色氢能、B05-02「沙戈荒」等新能源基地、B20-01 重点行业领域节能降碳、B20-03 零碳园区和零碳运输走廊建设、B20-04 循环经济助力降碳、B20-05 非二氧化碳温室气体减排、B20-06 碳达峰碳中和基础能力提升、B21-04 固体废物综合治理。

**层内资产**：`petro-ptx-modeling`（PtX 系统级建模 + 平准成本锚 + 可证伪判据）、`petro-green-h2-nh3`、`petro-co2-utilization`、`petro-saf`、`petro-dac-cu`、`petro-metal-fuel`、`petro-plastic-recycling`、`petro-lignin-aromatics`、`petro-mda`、`petro-bio-platform`、`petro-mes-photosynthesis`、`petro-geothermal`，以及跨线层 `petro-templates` / `petro-crosswalk` / `petro-registry` / `petro-index`。

**为什么稀缺**：TEA/LCA 数字大多躺在咨询报告与论文附录里，既不公开参数也不可复算；能给出「固定种子 + 独立复算 + 证据记录」的公开锚点很少。P 系 16 仓已具备这一形态（`tools/` 下固定种子蒙特卡洛 + Halton 独立复算，`evidence/` 记 `executed` 或 `numerically_reproduced`），但 16 仓均为 building 状态，参数侧仍以示例/占位为主（如 `petro-co2-utilization` 的 `data/params.example.json`）。

**怎么复用**：`petro-templates`（预注册、阶段门、失效模式、对照设计、数据纪律）+ `petro-crosswalk`（六轴映射与 SID-F* 失效模式）做方法层；`evidence-schema` 五级量表做证据格式；`ai-capsule` 可把一次复算封成可重放交付件。

**进入判据**：至少一条路线接入可公开引用的真实成本/产率参数，并完成一次独立复算。
**退出条件**：长期只能跑占位参数、拿不到可公开的真实数据 → 标记为「演示级」，不进入对外结论。

## 4. L4 · 城市更新与基础设施数字孪生交付层

**是什么**：一个最小语义 IR + 分层后端（IFC / Revit / Speckle），用「往返一致 + IDS 合规」把工程模型交付变成可审计的事。

**对应条目（8）**：B07-01 全国一体化算力网、B12-05 农村现代生活条件补短板、B13-01 地下管网建设改造、B13-02 宜居安居水平提升、B13-03 老旧街区厂区改造、B13-04 都市圈城际通勤效率提升、B15-01 基础教育扩优提质、B16-04 国家医学中心建设。

**层内资产**：`garden-openbim-adapter`（BIM-IR：IR→IFC 往返一致 4/4 精确、IDS 合规 2/2 零 fail、75 套工程模块包，含城市综合管廊/市政排水泵站/给水处理厂/数据中心微模块/洁净手术室等）、`ai-revit-refactored`（Revit 侧实现）、`urban-rural-cluster-sim`（城乡与城市群动态仿真 + 县域面板审计工具包）、`product-forge`（语义契约 + 规则包 + 证据门禁，17 个行业垂直端到端跑通）。

**为什么稀缺**：BIM 工具与 IFC 生态很成熟，但「一语义核 + 多后端 + 往返一致 + IDS 合规」的可审计交付链少见；多数团队要么绑死单一软件，要么交付的模型无法回读核对。城市更新类工程（管网、街区、算力机房、医院）恰好需要这种可核对的模型交付。

**怎么复用**：`product-forge` 的语义契约/规则包/证据门禁（`NOT_VERIFIED` / `STALE` 口径）直接复用；`evidence-schema` 的五态判定做口径；`score-universal-ir` 的「规则即数据」双向无损编解码是同构先例；`ai-capsule` 封交付件。

**进入判据**：Revit 路径在真实环境完成一次往返（否则一律记 `NOT_VERIFIED`）；或 IFC 路径接入真实工程模型并通过 IDS。
**退出条件**：长期无法获得 Windows + Revit 实机或真实工程数据 → 只保留 IFC 路径与文档，不宣称 Revit 侧能力。

## 5. L5 · 可复现交付件与内容工程留痕层（横向）

**是什么**：把「它怎么来的」和「它是什么」封在一起：生成命令 + 事实源 + 判据锚点 + 产物哈希，可验证、可重放。

**对应条目（1）**：B14-02 文艺精品创作引导扶持（音乐线）。

**层内资产**：`ai-capsule`（复现胶囊）、`onefact`（规格为唯一事实源，下游确定性编译）、`seam-audit`（把分块拼接的接缝变成可数判据）、`score-universal-ir`（任意乐谱 ⇄ 通用 IR 无损编解码，零依赖）、`bloom-scores`（十四套件 MIDI + 总谱 PDF + 制作报告）。

**为什么稀缺**：交付件很多，但「再出一份一模一样的」通常做不到——模型下线、脚本改版、判据换档之后，产物就失联了。内容工程里更明显：乐谱、音频、报告各自为政。L5 直接对应的工程条目很少，价值在**横向**：它给 L1–L4 的每一次复算、每一份回执、每一个模型交付提供统一的封装与重放能力。

**怎么复用**：直接复用 `ai-capsule` 的 pack/verify/replay；`evidence-schema` 的快照格式做哈希口径；`seam-audit` 的接缝判据可用于任何「分块生成再拼接」的产物。

**进入判据**：至少一条 L1–L4 的产物被封成胶囊并成功 replay。
**退出条件**：长期没有跨层调用 → 保持工具形态，不扩张为独立线。

## 6. 明确不进入的领域

- 交通网、水网、核电、算力网络、卫星互联网、低空等**公共基础设施建设**：72 条无对应资产中的大部分属于此类，本团队既无资产也无分工位置，只登记不进入。
- 民生服务类（养老托育、就业、社会关爱、文化设施）：无可运行资产；医疗类只做**主张审计**，不做服务或临床。
- 任何需要湿实验、实机或外部合作方的方向：没有条件前一律记 `NOT_VERIFIED`，不冒充通过。
- 任何投资额、规模、进度、成效数字：本仓不写（见预注册 E2）。

## 7. 优先级与下一步

1. **L1 + L2 立即推进**：战略价值与现有基础都最高、交付难度中等，且 L2 是 L1 的前置门。下一步是把已有判据接到**真实公开主张**上，产出可被第三方复算的回执，而不是再开新线。
2. **L5 低成本铺开**：难度最低，先给 L1/L2 的产物封胶囊，把横向能力变成默认动作。
3. **L3 / L4 条件触发**：都卡在数据或实机上（L3 缺真实成本/产率参数，L4 缺 Windows + Revit 实机与工程数据）。触发条件未满足前，只做方法层与文档，不对外宣称能力。
4. **不新开研究线**：瓶颈在外部使用者与真实数据，不在仓库数量（与 `garden-registry` 的收敛指令一致）。

## 8. 风险

| 风险 | 表现 | 缓解 |
|---|---|---|
| 把「相邻」当成「参与」 | 地图被误读为我们承担了某工程 | `related_repos` 只表示资产相邻；`METHOD.md` 的不可声称清单写死边界 |
| 自评乐观偏差 | 成熟度与缺口被高估 | 矩阵与成熟度均标注为自评；条目级用 `maturity=none` 如实登记 72 条空白 |
| 官方口径变化 | 109 项枚举与终稿差异未解决 | 13 条差额全部 `unverified`，不计入统计；等官方逐条说明再改判 |
| 数据/实机不可得 | L3/L4 长期停在占位参数与 `NOT_VERIFIED` | 进入/退出判据写死；未满足即降级，不冒充 |
| 快照过时 | `team_repos.json` 与真实仓库状态偏离 | 测试阻断指向空仓/不存在仓的映射；更新快照后重跑 |
