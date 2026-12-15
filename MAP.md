<!-- 本文件由 tools/build_map.py 生成，禁止手改；改数据请改 data/projects.yaml 后重跑生成器 -->

# “十五五”规划 109 项重大工程 · 战略地图（自动生成）

由 `tools/build_map.py` 从 `data/projects.yaml` 生成；表体禁止手改。
核验回执：`data/box_items.json`（官方 PDF 的 sha256 + 专栏条目抽取）。
来源分级、计数口径与边界见 [`docs/METHOD.md`](docs/METHOD.md)；分工判断见 [`docs/STRATEGY.md`](docs/STRATEGY.md)。

数据源 sha256：`b1b4b16c14300f1da02f8413c80cca872fdef2a5b2ec43ab859c16edd5b53f98`

## 1. 统计摘要

| 项 | 值 |
|---|---|
| 官方计数（6 方面） | 109 |
| 本仓已核验（verified） | 109 |
| 未核验（unverified，不计入 109） | 13 |
| 条目总数（《纲要》终稿专栏 2–23 编号条目） | 122 |

## 2. 来源清单

| id | 标题 | 发布方 | 日期 | 类型 | 链接 |
|---|---|---|---|---|---|
| fyp15-outline-ndrc | 中华人民共和国国民经济和社会发展第十五个五年规划纲要 | 国家发展和改革委员会（全文 PDF） | 2026-03 | 规划原文 | [链接](https://www.ndrc.gov.cn/fggz/fzzlgh/gjfzgh/202603/U020260317369114704096.pdf) |
| npc-resolution-2026-03-12 | 第十四届全国人民代表大会第四次会议关于国民经济和社会发展第十五个五年规划纲要的决议 | 中国政府网 | 2026-03-12 | 规划原文 | [链接](https://www.gov.cn/yaowen/liebiao/202603/content_7062501.htm) |
| gov-work-report-2026-03-05 | 李强在政府工作报告中介绍“十五五”时期主要目标指标、重大战略任务、重大工程项目 | 新华社（两会受权发布） | 2026-03-05 | 规划原文 | [链接](https://www.xinhuanet.com/politics/20260305/36f4b02e4e404ceb83b15d3146836805/c.html) |
| govcn-policy-brief-2026-03-05 | “十五五”时期主要目标和重大任务，一文看懂 | 中国政府网（政策解读） | 2026-03-05 | 部委解读 | [链接](https://www.gov.cn/zhengce/202603/content_7060728.htm) |
| ndrc-109-explainer-2026-06-01 | 透视109项重大工程① \| 为何选它们？ | 国家发展和改革委员会网站（中国发展改革报社） | 2026-06-01 | 部委解读 | [链接](https://www.ndrc.gov.cn/wsdwhfz/202606/t20260601_1405598_ext.html) |
| xinhua-109-infographic-2026-03-06 | “十五五”规划109项重大工程项目（新华社图解，中国人大网转载） | 新华社 / 中国人大网 | 2026-03-06 | 媒体转述 | [链接](http://www.npc.gov.cn/c2/c30834/202603/t20260306_452238.html) |

## 3. 按方面分组（官方 6 方面）

### 3.1 引领新质生产力发展（官方 28 / 已核 28）

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-01 | 高端新材料 | 产业基础能力和竞争力提升 | tool | missing_baseline | [materials-ria-audit](https://github.com/yimeng2026/materials-ria-audit)、[garden-matfalsify](https://github.com/yimeng2026/garden-matfalsify)、[garden-templates](https://github.com/yimeng2026/garden-templates) | 专栏2-01 | verified |
| FYP15-B02-02 | 基础零部件和元器件 | 产业基础能力和竞争力提升 | protocol | missing_data | [garden-vo2](https://github.com/yimeng2026/garden-vo2)、[garden-memristor](https://github.com/yimeng2026/garden-memristor)、[garden-nv-char](https://github.com/yimeng2026/garden-nv-char) | 专栏2-02 | verified |
| FYP15-B02-03 | 基础软件和工业软件 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-03 | verified |
| FYP15-B02-04 | 工业母机 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-04 | verified |
| FYP15-B02-05 | 高端仪器仪表 | 产业基础能力和竞争力提升 | protocol | missing_data | [garden-nv-char](https://github.com/yimeng2026/garden-nv-char) | 专栏2-05 | verified |
| FYP15-B02-06 | 重大技术装备 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-06 | verified |
| FYP15-B03-01 | 集成电路 | 新产业新赛道培育发展 | protocol | missing_data | [garden-memristor](https://github.com/yimeng2026/garden-memristor)、[garden-vo2](https://github.com/yimeng2026/garden-vo2)、[garden-benchmark](https://github.com/yimeng2026/garden-benchmark)、[garden-entropy-protocol](https://github.com/yimeng2026/garden-entropy-protocol) | 专栏3-01 | verified |
| FYP15-B03-02 | 具身智能 | 新产业新赛道培育发展 | protocol | missing_baseline | [garden-sim2real](https://github.com/yimeng2026/garden-sim2real) | 专栏3-02 | verified |
| FYP15-B03-03 | 生物制造 | 新产业新赛道培育发展 | doc | missing_data | [garden-cea](https://github.com/yimeng2026/garden-cea)、[flora-vcell-audit](https://github.com/yimeng2026/flora-vcell-audit) | 专栏3-03 | verified |
| FYP15-B03-04 | 新型电池 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-04 | verified |
| FYP15-B03-05 | 商业航天 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-05 | verified |
| FYP15-B03-06 | 国产大飞机 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-06 | verified |
| FYP15-B03-07 | 低空装备 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-07 | verified |
| FYP15-B03-08 | 绿色氢能 | 新产业新赛道培育发展 | tool | missing_data | [petro-green-h2-nh3](https://github.com/yimeng2026/petro-green-h2-nh3)、[petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling)、[petro-saf](https://github.com/yimeng2026/petro-saf) | 专栏3-08 | verified |
| FYP15-B03-09 | 脑机接口 | 新产业新赛道培育发展 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏3-09 | verified |
| FYP15-B03-10 | 高端医疗器械 | 新产业新赛道培育发展 | protocol | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit) | 专栏3-10 | verified |
| FYP15-B08-01 | 人工智能 | 前沿科技攻关 | tool | missing_baseline | [garden-contamination](https://github.com/yimeng2026/garden-contamination)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-baserate](https://github.com/yimeng2026/garden-baserate)、[garden-xai-falsify](https://github.com/yimeng2026/garden-xai-falsify)、[garden-claimcheck](https://github.com/yimeng2026/garden-claimcheck) | 专栏8-01 | verified |
| FYP15-B08-02 | 量子科技 | 前沿科技攻关 | doc | missing_baseline | [garden-qsafe-edge](https://github.com/yimeng2026/garden-qsafe-edge) | 专栏8-02 | verified |
| FYP15-B08-03 | 可控核聚变 | 前沿科技攻关 | none | no_asset | — | 专栏8-03 | verified |
| FYP15-B08-04 | 生命科学与生物技术 | 前沿科技攻关 | tool | missing_baseline | [flora-vcell-audit](https://github.com/yimeng2026/flora-vcell-audit)、[drug-line](https://github.com/yimeng2026/drug-line)、[sylva-vea](https://github.com/yimeng2026/sylva-vea)、[sylva-sva](https://github.com/yimeng2026/sylva-sva)、[garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify) | 专栏8-04 | verified |
| FYP15-B08-05 | 脑科学与类脑研究 | 前沿科技攻关 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏8-05 | verified |
| FYP15-B08-06 | 重大疾病防治与创新药研发 | 前沿科技攻关 | tool | missing_data | [drug-line](https://github.com/yimeng2026/drug-line)、[sylva-ctia](https://github.com/yimeng2026/sylva-ctia)、[garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit)、[evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏8-06 | verified |
| FYP15-B08-07 | 深海深地极地探测 | 前沿科技攻关 | none | no_asset | — | 专栏8-07 | verified |
| FYP15-B08-08 | 深空探索 | 前沿科技攻关 | none | no_asset | — | 专栏8-08 | verified |
| FYP15-B09-01 | 国家实验室体系 | 创新基础能力提升 | none | no_asset | — | 专栏9-01 | verified |
| FYP15-B09-02 | 重大科技基础设施 | 创新基础能力提升 | none | no_asset | — | 专栏9-02 | verified |
| FYP15-B09-03 | 区域创新体系 | 创新基础能力提升 | none | no_asset | — | 专栏9-03 | verified |
| FYP15-B09-04 | 科技基础条件平台 | 创新基础能力提升 | tool | missing_baseline | [garden-benchmark](https://github.com/yimeng2026/garden-benchmark)、[garden-opendata-test](https://github.com/yimeng2026/garden-opendata-test)、[garden-null-registry](https://github.com/yimeng2026/garden-null-registry) | 专栏9-04 | verified |

### 3.2 构建现代化基础设施体系（官方 23 / 已核 23）

> 图解枚举中「对外开放平台功能提升」只计 2 条（专栏 11 的第 04、05 条），终稿专栏 11 另有 3 条未计入，见 unverified。

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B04-01 | “八纵八横”高速铁路主通道 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-01 | verified |
| FYP15-B04-02 | 普速铁路网 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-02 | verified |
| FYP15-B04-03 | 国家公路网 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-03 | verified |
| FYP15-B04-04 | 沿海港口 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-04 | verified |
| FYP15-B04-05 | 内河高等级航道 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-05 | verified |
| FYP15-B04-06 | 现代化机场体系 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-06 | verified |
| FYP15-B05-01 | 重大水电及水风光一体化基地 | 新型能源体系建设 | none | no_asset | — | 专栏5-01 | verified |
| FYP15-B05-02 | “沙戈荒”等新能源基地 | 新型能源体系建设 | tool | missing_data | [petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling) | 专栏5-02 | verified |
| FYP15-B05-03 | 海上风电基地 | 新型能源体系建设 | none | no_asset | — | 专栏5-03 | verified |
| FYP15-B05-04 | 沿海核电 | 新型能源体系建设 | none | no_asset | — | 专栏5-04 | verified |
| FYP15-B05-05 | 电力输送通道 | 新型能源体系建设 | none | no_asset | — | 专栏5-05 | verified |
| FYP15-B05-06 | 电力互济工程 | 新型能源体系建设 | none | no_asset | — | 专栏5-06 | verified |
| FYP15-B05-07 | 天然气管网 | 新型能源体系建设 | none | no_asset | — | 专栏5-07 | verified |
| FYP15-B06-01 | 防洪减灾 | 现代化水网建设 | none | no_asset | — | 专栏6-01 | verified |
| FYP15-B06-02 | 重大引调水 | 现代化水网建设 | none | no_asset | — | 专栏6-02 | verified |
| FYP15-B06-03 | 供水灌溉 | 现代化水网建设 | none | no_asset | — | 专栏6-03 | verified |
| FYP15-B07-01 | 全国一体化算力网 | 新型基础设施建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter) | 专栏7-01 | verified |
| FYP15-B07-02 | 卫星互联网 | 新型基础设施建设 | none | no_asset | — | 专栏7-02 | verified |
| FYP15-B07-03 | 信息通信网络 | 新型基础设施建设 | none | no_asset | — | 专栏7-03 | verified |
| FYP15-B07-04 | 数据基础设施 | 新型基础设施建设 | tool | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-opendata-test](https://github.com/yimeng2026/garden-opendata-test) | 专栏7-04 | verified |
| FYP15-B07-05 | 低空基础设施 | 新型基础设施建设 | none | no_asset | — | 专栏7-05 | verified |
| FYP15-B11-04 | 边境口岸 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-04 | verified |
| FYP15-B11-05 | 中欧（亚）班列集结中心 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-05 | verified |

### 3.3 促进城乡融合发展（官方 9 / 已核 9）

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B12-01 | 高标准农田建设 | 农业农村现代化建设 | none | no_asset | — | 专栏12-01 | verified |
| FYP15-B12-02 | 现代种业发展 | 农业农村现代化建设 | none | no_asset | — | 专栏12-02 | verified |
| FYP15-B12-03 | 动植物疫情疫病防控 | 农业农村现代化建设 | none | no_asset | — | 专栏12-03 | verified |
| FYP15-B12-04 | 农业面源污染治理 | 农业农村现代化建设 | none | no_asset | — | 专栏12-04 | verified |
| FYP15-B12-05 | 农村现代生活条件补短板 | 农业农村现代化建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏12-05 | verified |
| FYP15-B13-01 | 地下管网建设改造 | 城市更新和都市圈建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter)、[ai-revit-refactored](https://github.com/yimeng2026/ai-revit-refactored) | 专栏13-01 | verified |
| FYP15-B13-02 | 宜居安居水平提升 | 城市更新和都市圈建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏13-02 | verified |
| FYP15-B13-03 | 老旧街区厂区改造 | 城市更新和都市圈建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter)、[ai-revit-refactored](https://github.com/yimeng2026/ai-revit-refactored) | 专栏13-03 | verified |
| FYP15-B13-04 | 都市圈城际通勤效率提升 | 城市更新和都市圈建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏13-04 | verified |

### 3.4 保障和改善民生（官方 25 / 已核 25）

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B14-01 | 党的创新理论研究阐释 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-01 | verified |
| FYP15-B14-02 | 文艺精品创作引导扶持 | 社会主义文化繁荣发展 | tool | missing_baseline | [bloom-scores](https://github.com/yimeng2026/bloom-scores)、[score-universal-ir](https://github.com/yimeng2026/score-universal-ir)、[seam-audit](https://github.com/yimeng2026/seam-audit) | 专栏14-02 | verified |
| FYP15-B14-03 | 公共文化设施建设 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-03 | verified |
| FYP15-B14-04 | 文化遗产保护传承利用 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-04 | verified |
| FYP15-B14-05 | 文化和旅游深度融合发展 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-05 | verified |
| FYP15-B15-01 | 基础教育扩优提质 | 高质量教育体系建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏15-01 | verified |
| FYP15-B15-02 | 优质高等教育资源扩容 | 高质量教育体系建设 | none | no_asset | — | 专栏15-02 | verified |
| FYP15-B15-03 | 现代职业教育体系建设 | 高质量教育体系建设 | none | no_asset | — | 专栏15-03 | verified |
| FYP15-B15-04 | 特殊教育补短板 | 高质量教育体系建设 | none | no_asset | — | 专栏15-04 | verified |
| FYP15-B16-01 | 公共卫生能力建设 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-01 | verified |
| FYP15-B16-02 | 优质医疗服务提升 | 健康中国建设 | protocol | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[sylva-ctia](https://github.com/yimeng2026/sylva-ctia)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit) | 专栏16-02 | verified |
| FYP15-B16-03 | 医疗卫生强基 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-03 | verified |
| FYP15-B16-04 | 国家医学中心建设 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter) | 专栏16-04 | verified |
| FYP15-B16-05 | 重点人群医疗服务补短板 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-05 | verified |
| FYP15-B16-06 | 中医药传承创新 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-cea](https://github.com/yimeng2026/garden-cea) | 专栏16-06 | verified |
| FYP15-B16-07 | 体育场地设施建设 | 健康中国建设 | none | no_asset | — | 专栏16-07 | verified |
| FYP15-B17-01 | 养老机构提质增效 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-01 | verified |
| FYP15-B17-02 | 社区养老服务提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-02 | verified |
| FYP15-B17-03 | 医养结合能力提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-03 | verified |
| FYP15-B17-04 | 普惠托育扩容提质 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-04 | verified |
| FYP15-B17-05 | 生育医疗服务提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-05 | verified |
| FYP15-B19-01 | 困境儿童和留守儿童关爱 | 社会关爱服务提升 | none | no_asset | — | 专栏19-01 | verified |
| FYP15-B19-02 | 退役军人优抚和烈士褒扬 | 社会关爱服务提升 | none | no_asset | — | 专栏19-02 | verified |
| FYP15-B19-03 | 残疾人服务 | 社会关爱服务提升 | none | no_asset | — | 专栏19-03 | verified |
| FYP15-B19-04 | 公益性殡葬服务 | 社会关爱服务提升 | none | no_asset | — | 专栏19-04 | verified |

### 3.5 推动绿色低碳转型（官方 18 / 已核 18）

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B20-01 | 重点行业领域节能降碳 | 碳达峰碳中和 | protocol | missing_baseline | [petro-templates](https://github.com/yimeng2026/petro-templates)、[petro-crosswalk](https://github.com/yimeng2026/petro-crosswalk) | 专栏20-01 | verified |
| FYP15-B20-02 | 煤炭消费清洁替代 | 碳达峰碳中和 | none | no_asset | — | 专栏20-02 | verified |
| FYP15-B20-03 | 零碳园区和零碳运输走廊建设 | 碳达峰碳中和 | tool | missing_data | [petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling) | 专栏20-03 | verified |
| FYP15-B20-04 | 循环经济助力降碳 | 碳达峰碳中和 | tool | missing_data | [petro-plastic-recycling](https://github.com/yimeng2026/petro-plastic-recycling)、[petro-co2-utilization](https://github.com/yimeng2026/petro-co2-utilization)、[petro-metal-fuel](https://github.com/yimeng2026/petro-metal-fuel) | 专栏20-04 | verified |
| FYP15-B20-05 | 非二氧化碳温室气体减排 | 碳达峰碳中和 | tool | missing_data | [petro-mda](https://github.com/yimeng2026/petro-mda) | 专栏20-05 | verified |
| FYP15-B20-06 | 碳达峰碳中和基础能力提升 | 碳达峰碳中和 | protocol | missing_baseline | [petro-templates](https://github.com/yimeng2026/petro-templates)、[petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling)、[garden-forecast-null](https://github.com/yimeng2026/garden-forecast-null) | 专栏20-06 | verified |
| FYP15-B21-01 | 大气污染防治提升 | 环境质量提升 | none | no_asset | — | 专栏21-01 | verified |
| FYP15-B21-02 | 水资源、水环境、水生态统筹治理 | 环境质量提升 | none | no_asset | — | 专栏21-02 | verified |
| FYP15-B21-03 | 土壤污染源头防控和治理 | 环境质量提升 | none | no_asset | — | 专栏21-03 | verified |
| FYP15-B21-04 | 固体废物综合治理 | 环境质量提升 | tool | missing_baseline | [petro-plastic-recycling](https://github.com/yimeng2026/petro-plastic-recycling) | 专栏21-04 | verified |
| FYP15-B21-05 | 危险废物重点管控 | 环境质量提升 | none | no_asset | — | 专栏21-05 | verified |
| FYP15-B21-06 | 新污染物协同治理 | 环境质量提升 | none | no_asset | — | 专栏21-06 | verified |
| FYP15-B22-01 | “三北”工程六期 | 生态保护修复 | none | no_asset | — | 专栏22-01 | verified |
| FYP15-B22-02 | 青藏高原生态屏障区生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-02 | verified |
| FYP15-B22-03 | 长江重点生态区生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-03 | verified |
| FYP15-B22-04 | 南方丘陵山地带生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-04 | verified |
| FYP15-B22-05 | 海岸带生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-05 | verified |
| FYP15-B22-06 | 自然保护地体系建设与野生动植物保护 | 生态保护修复 | none | no_asset | — | 专栏22-06 | verified |

### 3.6 重点领域安全保障（官方 6 / 已核 6）

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B23-01 | 粮食储备 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-01 | verified |
| FYP15-B23-02 | 油气勘探开发和储备 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-02 | verified |
| FYP15-B23-03 | 煤制油气基地 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-03 | verified |
| FYP15-B23-04 | 新一轮找矿突破 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-04 | verified |
| FYP15-B23-05 | 战略物资储备和应急救援 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-05 | verified |
| FYP15-B23-06 | 灾害监测预报体系 | 重点领域安全保障能力提升 | protocol | missing_baseline | [garden-forecast-null](https://github.com/yimeng2026/garden-forecast-null) | 专栏23-06 | verified |

## 4. 按成熟度分组（仅已核验 109 项）

### none（71）· 无对应资产

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-03 | 基础软件和工业软件 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-03 | verified |
| FYP15-B02-04 | 工业母机 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-04 | verified |
| FYP15-B02-06 | 重大技术装备 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-06 | verified |
| FYP15-B03-04 | 新型电池 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-04 | verified |
| FYP15-B03-05 | 商业航天 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-05 | verified |
| FYP15-B03-06 | 国产大飞机 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-06 | verified |
| FYP15-B03-07 | 低空装备 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-07 | verified |
| FYP15-B04-01 | “八纵八横”高速铁路主通道 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-01 | verified |
| FYP15-B04-02 | 普速铁路网 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-02 | verified |
| FYP15-B04-03 | 国家公路网 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-03 | verified |
| FYP15-B04-04 | 沿海港口 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-04 | verified |
| FYP15-B04-05 | 内河高等级航道 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-05 | verified |
| FYP15-B04-06 | 现代化机场体系 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-06 | verified |
| FYP15-B05-01 | 重大水电及水风光一体化基地 | 新型能源体系建设 | none | no_asset | — | 专栏5-01 | verified |
| FYP15-B05-03 | 海上风电基地 | 新型能源体系建设 | none | no_asset | — | 专栏5-03 | verified |
| FYP15-B05-04 | 沿海核电 | 新型能源体系建设 | none | no_asset | — | 专栏5-04 | verified |
| FYP15-B05-05 | 电力输送通道 | 新型能源体系建设 | none | no_asset | — | 专栏5-05 | verified |
| FYP15-B05-06 | 电力互济工程 | 新型能源体系建设 | none | no_asset | — | 专栏5-06 | verified |
| FYP15-B05-07 | 天然气管网 | 新型能源体系建设 | none | no_asset | — | 专栏5-07 | verified |
| FYP15-B06-01 | 防洪减灾 | 现代化水网建设 | none | no_asset | — | 专栏6-01 | verified |
| FYP15-B06-02 | 重大引调水 | 现代化水网建设 | none | no_asset | — | 专栏6-02 | verified |
| FYP15-B06-03 | 供水灌溉 | 现代化水网建设 | none | no_asset | — | 专栏6-03 | verified |
| FYP15-B07-02 | 卫星互联网 | 新型基础设施建设 | none | no_asset | — | 专栏7-02 | verified |
| FYP15-B07-03 | 信息通信网络 | 新型基础设施建设 | none | no_asset | — | 专栏7-03 | verified |
| FYP15-B07-05 | 低空基础设施 | 新型基础设施建设 | none | no_asset | — | 专栏7-05 | verified |
| FYP15-B08-03 | 可控核聚变 | 前沿科技攻关 | none | no_asset | — | 专栏8-03 | verified |
| FYP15-B08-07 | 深海深地极地探测 | 前沿科技攻关 | none | no_asset | — | 专栏8-07 | verified |
| FYP15-B08-08 | 深空探索 | 前沿科技攻关 | none | no_asset | — | 专栏8-08 | verified |
| FYP15-B09-01 | 国家实验室体系 | 创新基础能力提升 | none | no_asset | — | 专栏9-01 | verified |
| FYP15-B09-02 | 重大科技基础设施 | 创新基础能力提升 | none | no_asset | — | 专栏9-02 | verified |
| FYP15-B09-03 | 区域创新体系 | 创新基础能力提升 | none | no_asset | — | 专栏9-03 | verified |
| FYP15-B11-04 | 边境口岸 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-04 | verified |
| FYP15-B11-05 | 中欧（亚）班列集结中心 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-05 | verified |
| FYP15-B12-01 | 高标准农田建设 | 农业农村现代化建设 | none | no_asset | — | 专栏12-01 | verified |
| FYP15-B12-02 | 现代种业发展 | 农业农村现代化建设 | none | no_asset | — | 专栏12-02 | verified |
| FYP15-B12-03 | 动植物疫情疫病防控 | 农业农村现代化建设 | none | no_asset | — | 专栏12-03 | verified |
| FYP15-B12-04 | 农业面源污染治理 | 农业农村现代化建设 | none | no_asset | — | 专栏12-04 | verified |
| FYP15-B14-01 | 党的创新理论研究阐释 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-01 | verified |
| FYP15-B14-03 | 公共文化设施建设 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-03 | verified |
| FYP15-B14-04 | 文化遗产保护传承利用 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-04 | verified |
| FYP15-B14-05 | 文化和旅游深度融合发展 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-05 | verified |
| FYP15-B15-02 | 优质高等教育资源扩容 | 高质量教育体系建设 | none | no_asset | — | 专栏15-02 | verified |
| FYP15-B15-03 | 现代职业教育体系建设 | 高质量教育体系建设 | none | no_asset | — | 专栏15-03 | verified |
| FYP15-B15-04 | 特殊教育补短板 | 高质量教育体系建设 | none | no_asset | — | 专栏15-04 | verified |
| FYP15-B16-07 | 体育场地设施建设 | 健康中国建设 | none | no_asset | — | 专栏16-07 | verified |
| FYP15-B17-01 | 养老机构提质增效 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-01 | verified |
| FYP15-B17-02 | 社区养老服务提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-02 | verified |
| FYP15-B17-03 | 医养结合能力提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-03 | verified |
| FYP15-B17-04 | 普惠托育扩容提质 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-04 | verified |
| FYP15-B17-05 | 生育医疗服务提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-05 | verified |
| FYP15-B19-01 | 困境儿童和留守儿童关爱 | 社会关爱服务提升 | none | no_asset | — | 专栏19-01 | verified |
| FYP15-B19-02 | 退役军人优抚和烈士褒扬 | 社会关爱服务提升 | none | no_asset | — | 专栏19-02 | verified |
| FYP15-B19-03 | 残疾人服务 | 社会关爱服务提升 | none | no_asset | — | 专栏19-03 | verified |
| FYP15-B19-04 | 公益性殡葬服务 | 社会关爱服务提升 | none | no_asset | — | 专栏19-04 | verified |
| FYP15-B20-02 | 煤炭消费清洁替代 | 碳达峰碳中和 | none | no_asset | — | 专栏20-02 | verified |
| FYP15-B21-01 | 大气污染防治提升 | 环境质量提升 | none | no_asset | — | 专栏21-01 | verified |
| FYP15-B21-02 | 水资源、水环境、水生态统筹治理 | 环境质量提升 | none | no_asset | — | 专栏21-02 | verified |
| FYP15-B21-03 | 土壤污染源头防控和治理 | 环境质量提升 | none | no_asset | — | 专栏21-03 | verified |
| FYP15-B21-05 | 危险废物重点管控 | 环境质量提升 | none | no_asset | — | 专栏21-05 | verified |
| FYP15-B21-06 | 新污染物协同治理 | 环境质量提升 | none | no_asset | — | 专栏21-06 | verified |
| FYP15-B22-01 | “三北”工程六期 | 生态保护修复 | none | no_asset | — | 专栏22-01 | verified |
| FYP15-B22-02 | 青藏高原生态屏障区生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-02 | verified |
| FYP15-B22-03 | 长江重点生态区生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-03 | verified |
| FYP15-B22-04 | 南方丘陵山地带生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-04 | verified |
| FYP15-B22-05 | 海岸带生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-05 | verified |
| FYP15-B22-06 | 自然保护地体系建设与野生动植物保护 | 生态保护修复 | none | no_asset | — | 专栏22-06 | verified |
| FYP15-B23-01 | 粮食储备 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-01 | verified |
| FYP15-B23-02 | 油气勘探开发和储备 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-02 | verified |
| FYP15-B23-03 | 煤制油气基地 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-03 | verified |
| FYP15-B23-04 | 新一轮找矿突破 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-04 | verified |
| FYP15-B23-05 | 战略物资储备和应急救援 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-05 | verified |

### doc（9）· 仅有文档/案例/审计钩子登记

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B03-03 | 生物制造 | 新产业新赛道培育发展 | doc | missing_data | [garden-cea](https://github.com/yimeng2026/garden-cea)、[flora-vcell-audit](https://github.com/yimeng2026/flora-vcell-audit) | 专栏3-03 | verified |
| FYP15-B03-09 | 脑机接口 | 新产业新赛道培育发展 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏3-09 | verified |
| FYP15-B08-02 | 量子科技 | 前沿科技攻关 | doc | missing_baseline | [garden-qsafe-edge](https://github.com/yimeng2026/garden-qsafe-edge) | 专栏8-02 | verified |
| FYP15-B08-05 | 脑科学与类脑研究 | 前沿科技攻关 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏8-05 | verified |
| FYP15-B16-01 | 公共卫生能力建设 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-01 | verified |
| FYP15-B16-03 | 医疗卫生强基 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-03 | verified |
| FYP15-B16-04 | 国家医学中心建设 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter) | 专栏16-04 | verified |
| FYP15-B16-05 | 重点人群医疗服务补短板 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-05 | verified |
| FYP15-B16-06 | 中医药传承创新 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-cea](https://github.com/yimeng2026/garden-cea) | 专栏16-06 | verified |

### protocol（9）· 有可 fork 的协议/模板/判据，无本条目专属数据

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-02 | 基础零部件和元器件 | 产业基础能力和竞争力提升 | protocol | missing_data | [garden-vo2](https://github.com/yimeng2026/garden-vo2)、[garden-memristor](https://github.com/yimeng2026/garden-memristor)、[garden-nv-char](https://github.com/yimeng2026/garden-nv-char) | 专栏2-02 | verified |
| FYP15-B02-05 | 高端仪器仪表 | 产业基础能力和竞争力提升 | protocol | missing_data | [garden-nv-char](https://github.com/yimeng2026/garden-nv-char) | 专栏2-05 | verified |
| FYP15-B03-01 | 集成电路 | 新产业新赛道培育发展 | protocol | missing_data | [garden-memristor](https://github.com/yimeng2026/garden-memristor)、[garden-vo2](https://github.com/yimeng2026/garden-vo2)、[garden-benchmark](https://github.com/yimeng2026/garden-benchmark)、[garden-entropy-protocol](https://github.com/yimeng2026/garden-entropy-protocol) | 专栏3-01 | verified |
| FYP15-B03-02 | 具身智能 | 新产业新赛道培育发展 | protocol | missing_baseline | [garden-sim2real](https://github.com/yimeng2026/garden-sim2real) | 专栏3-02 | verified |
| FYP15-B03-10 | 高端医疗器械 | 新产业新赛道培育发展 | protocol | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit) | 专栏3-10 | verified |
| FYP15-B16-02 | 优质医疗服务提升 | 健康中国建设 | protocol | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[sylva-ctia](https://github.com/yimeng2026/sylva-ctia)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit) | 专栏16-02 | verified |
| FYP15-B20-01 | 重点行业领域节能降碳 | 碳达峰碳中和 | protocol | missing_baseline | [petro-templates](https://github.com/yimeng2026/petro-templates)、[petro-crosswalk](https://github.com/yimeng2026/petro-crosswalk) | 专栏20-01 | verified |
| FYP15-B20-06 | 碳达峰碳中和基础能力提升 | 碳达峰碳中和 | protocol | missing_baseline | [petro-templates](https://github.com/yimeng2026/petro-templates)、[petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling)、[garden-forecast-null](https://github.com/yimeng2026/garden-forecast-null) | 专栏20-06 | verified |
| FYP15-B23-06 | 灾害监测预报体系 | 重点领域安全保障能力提升 | protocol | missing_baseline | [garden-forecast-null](https://github.com/yimeng2026/garden-forecast-null) | 专栏23-06 | verified |

### tool（20）· 有可运行工具/脚本/可复算证据

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-01 | 高端新材料 | 产业基础能力和竞争力提升 | tool | missing_baseline | [materials-ria-audit](https://github.com/yimeng2026/materials-ria-audit)、[garden-matfalsify](https://github.com/yimeng2026/garden-matfalsify)、[garden-templates](https://github.com/yimeng2026/garden-templates) | 专栏2-01 | verified |
| FYP15-B03-08 | 绿色氢能 | 新产业新赛道培育发展 | tool | missing_data | [petro-green-h2-nh3](https://github.com/yimeng2026/petro-green-h2-nh3)、[petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling)、[petro-saf](https://github.com/yimeng2026/petro-saf) | 专栏3-08 | verified |
| FYP15-B05-02 | “沙戈荒”等新能源基地 | 新型能源体系建设 | tool | missing_data | [petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling) | 专栏5-02 | verified |
| FYP15-B07-01 | 全国一体化算力网 | 新型基础设施建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter) | 专栏7-01 | verified |
| FYP15-B07-04 | 数据基础设施 | 新型基础设施建设 | tool | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-opendata-test](https://github.com/yimeng2026/garden-opendata-test) | 专栏7-04 | verified |
| FYP15-B08-01 | 人工智能 | 前沿科技攻关 | tool | missing_baseline | [garden-contamination](https://github.com/yimeng2026/garden-contamination)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-baserate](https://github.com/yimeng2026/garden-baserate)、[garden-xai-falsify](https://github.com/yimeng2026/garden-xai-falsify)、[garden-claimcheck](https://github.com/yimeng2026/garden-claimcheck) | 专栏8-01 | verified |
| FYP15-B08-04 | 生命科学与生物技术 | 前沿科技攻关 | tool | missing_baseline | [flora-vcell-audit](https://github.com/yimeng2026/flora-vcell-audit)、[drug-line](https://github.com/yimeng2026/drug-line)、[sylva-vea](https://github.com/yimeng2026/sylva-vea)、[sylva-sva](https://github.com/yimeng2026/sylva-sva)、[garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify) | 专栏8-04 | verified |
| FYP15-B08-06 | 重大疾病防治与创新药研发 | 前沿科技攻关 | tool | missing_data | [drug-line](https://github.com/yimeng2026/drug-line)、[sylva-ctia](https://github.com/yimeng2026/sylva-ctia)、[garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit)、[evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏8-06 | verified |
| FYP15-B09-04 | 科技基础条件平台 | 创新基础能力提升 | tool | missing_baseline | [garden-benchmark](https://github.com/yimeng2026/garden-benchmark)、[garden-opendata-test](https://github.com/yimeng2026/garden-opendata-test)、[garden-null-registry](https://github.com/yimeng2026/garden-null-registry) | 专栏9-04 | verified |
| FYP15-B12-05 | 农村现代生活条件补短板 | 农业农村现代化建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏12-05 | verified |
| FYP15-B13-01 | 地下管网建设改造 | 城市更新和都市圈建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter)、[ai-revit-refactored](https://github.com/yimeng2026/ai-revit-refactored) | 专栏13-01 | verified |
| FYP15-B13-02 | 宜居安居水平提升 | 城市更新和都市圈建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏13-02 | verified |
| FYP15-B13-03 | 老旧街区厂区改造 | 城市更新和都市圈建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter)、[ai-revit-refactored](https://github.com/yimeng2026/ai-revit-refactored) | 专栏13-03 | verified |
| FYP15-B13-04 | 都市圈城际通勤效率提升 | 城市更新和都市圈建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏13-04 | verified |
| FYP15-B14-02 | 文艺精品创作引导扶持 | 社会主义文化繁荣发展 | tool | missing_baseline | [bloom-scores](https://github.com/yimeng2026/bloom-scores)、[score-universal-ir](https://github.com/yimeng2026/score-universal-ir)、[seam-audit](https://github.com/yimeng2026/seam-audit) | 专栏14-02 | verified |
| FYP15-B15-01 | 基础教育扩优提质 | 高质量教育体系建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏15-01 | verified |
| FYP15-B20-03 | 零碳园区和零碳运输走廊建设 | 碳达峰碳中和 | tool | missing_data | [petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling) | 专栏20-03 | verified |
| FYP15-B20-04 | 循环经济助力降碳 | 碳达峰碳中和 | tool | missing_data | [petro-plastic-recycling](https://github.com/yimeng2026/petro-plastic-recycling)、[petro-co2-utilization](https://github.com/yimeng2026/petro-co2-utilization)、[petro-metal-fuel](https://github.com/yimeng2026/petro-metal-fuel) | 专栏20-04 | verified |
| FYP15-B20-05 | 非二氧化碳温室气体减排 | 碳达峰碳中和 | tool | missing_data | [petro-mda](https://github.com/yimeng2026/petro-mda) | 专栏20-05 | verified |
| FYP15-B21-04 | 固体废物综合治理 | 环境质量提升 | tool | missing_baseline | [petro-plastic-recycling](https://github.com/yimeng2026/petro-plastic-recycling) | 专栏21-04 | verified |

## 5. 按能力缺口分组（仅已核验 109 项）

### no_asset（71）· 本团队无对应资产（完全空白）

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-03 | 基础软件和工业软件 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-03 | verified |
| FYP15-B02-04 | 工业母机 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-04 | verified |
| FYP15-B02-06 | 重大技术装备 | 产业基础能力和竞争力提升 | none | no_asset | — | 专栏2-06 | verified |
| FYP15-B03-04 | 新型电池 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-04 | verified |
| FYP15-B03-05 | 商业航天 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-05 | verified |
| FYP15-B03-06 | 国产大飞机 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-06 | verified |
| FYP15-B03-07 | 低空装备 | 新产业新赛道培育发展 | none | no_asset | — | 专栏3-07 | verified |
| FYP15-B04-01 | “八纵八横”高速铁路主通道 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-01 | verified |
| FYP15-B04-02 | 普速铁路网 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-02 | verified |
| FYP15-B04-03 | 国家公路网 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-03 | verified |
| FYP15-B04-04 | 沿海港口 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-04 | verified |
| FYP15-B04-05 | 内河高等级航道 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-05 | verified |
| FYP15-B04-06 | 现代化机场体系 | 国家综合立体交通网建设 | none | no_asset | — | 专栏4-06 | verified |
| FYP15-B05-01 | 重大水电及水风光一体化基地 | 新型能源体系建设 | none | no_asset | — | 专栏5-01 | verified |
| FYP15-B05-03 | 海上风电基地 | 新型能源体系建设 | none | no_asset | — | 专栏5-03 | verified |
| FYP15-B05-04 | 沿海核电 | 新型能源体系建设 | none | no_asset | — | 专栏5-04 | verified |
| FYP15-B05-05 | 电力输送通道 | 新型能源体系建设 | none | no_asset | — | 专栏5-05 | verified |
| FYP15-B05-06 | 电力互济工程 | 新型能源体系建设 | none | no_asset | — | 专栏5-06 | verified |
| FYP15-B05-07 | 天然气管网 | 新型能源体系建设 | none | no_asset | — | 专栏5-07 | verified |
| FYP15-B06-01 | 防洪减灾 | 现代化水网建设 | none | no_asset | — | 专栏6-01 | verified |
| FYP15-B06-02 | 重大引调水 | 现代化水网建设 | none | no_asset | — | 专栏6-02 | verified |
| FYP15-B06-03 | 供水灌溉 | 现代化水网建设 | none | no_asset | — | 专栏6-03 | verified |
| FYP15-B07-02 | 卫星互联网 | 新型基础设施建设 | none | no_asset | — | 专栏7-02 | verified |
| FYP15-B07-03 | 信息通信网络 | 新型基础设施建设 | none | no_asset | — | 专栏7-03 | verified |
| FYP15-B07-05 | 低空基础设施 | 新型基础设施建设 | none | no_asset | — | 专栏7-05 | verified |
| FYP15-B08-03 | 可控核聚变 | 前沿科技攻关 | none | no_asset | — | 专栏8-03 | verified |
| FYP15-B08-07 | 深海深地极地探测 | 前沿科技攻关 | none | no_asset | — | 专栏8-07 | verified |
| FYP15-B08-08 | 深空探索 | 前沿科技攻关 | none | no_asset | — | 专栏8-08 | verified |
| FYP15-B09-01 | 国家实验室体系 | 创新基础能力提升 | none | no_asset | — | 专栏9-01 | verified |
| FYP15-B09-02 | 重大科技基础设施 | 创新基础能力提升 | none | no_asset | — | 专栏9-02 | verified |
| FYP15-B09-03 | 区域创新体系 | 创新基础能力提升 | none | no_asset | — | 专栏9-03 | verified |
| FYP15-B11-04 | 边境口岸 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-04 | verified |
| FYP15-B11-05 | 中欧（亚）班列集结中心 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-05 | verified |
| FYP15-B12-01 | 高标准农田建设 | 农业农村现代化建设 | none | no_asset | — | 专栏12-01 | verified |
| FYP15-B12-02 | 现代种业发展 | 农业农村现代化建设 | none | no_asset | — | 专栏12-02 | verified |
| FYP15-B12-03 | 动植物疫情疫病防控 | 农业农村现代化建设 | none | no_asset | — | 专栏12-03 | verified |
| FYP15-B12-04 | 农业面源污染治理 | 农业农村现代化建设 | none | no_asset | — | 专栏12-04 | verified |
| FYP15-B14-01 | 党的创新理论研究阐释 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-01 | verified |
| FYP15-B14-03 | 公共文化设施建设 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-03 | verified |
| FYP15-B14-04 | 文化遗产保护传承利用 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-04 | verified |
| FYP15-B14-05 | 文化和旅游深度融合发展 | 社会主义文化繁荣发展 | none | no_asset | — | 专栏14-05 | verified |
| FYP15-B15-02 | 优质高等教育资源扩容 | 高质量教育体系建设 | none | no_asset | — | 专栏15-02 | verified |
| FYP15-B15-03 | 现代职业教育体系建设 | 高质量教育体系建设 | none | no_asset | — | 专栏15-03 | verified |
| FYP15-B15-04 | 特殊教育补短板 | 高质量教育体系建设 | none | no_asset | — | 专栏15-04 | verified |
| FYP15-B16-07 | 体育场地设施建设 | 健康中国建设 | none | no_asset | — | 专栏16-07 | verified |
| FYP15-B17-01 | 养老机构提质增效 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-01 | verified |
| FYP15-B17-02 | 社区养老服务提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-02 | verified |
| FYP15-B17-03 | 医养结合能力提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-03 | verified |
| FYP15-B17-04 | 普惠托育扩容提质 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-04 | verified |
| FYP15-B17-05 | 生育医疗服务提升 | “一老一小”服务优化提升 | none | no_asset | — | 专栏17-05 | verified |
| FYP15-B19-01 | 困境儿童和留守儿童关爱 | 社会关爱服务提升 | none | no_asset | — | 专栏19-01 | verified |
| FYP15-B19-02 | 退役军人优抚和烈士褒扬 | 社会关爱服务提升 | none | no_asset | — | 专栏19-02 | verified |
| FYP15-B19-03 | 残疾人服务 | 社会关爱服务提升 | none | no_asset | — | 专栏19-03 | verified |
| FYP15-B19-04 | 公益性殡葬服务 | 社会关爱服务提升 | none | no_asset | — | 专栏19-04 | verified |
| FYP15-B20-02 | 煤炭消费清洁替代 | 碳达峰碳中和 | none | no_asset | — | 专栏20-02 | verified |
| FYP15-B21-01 | 大气污染防治提升 | 环境质量提升 | none | no_asset | — | 专栏21-01 | verified |
| FYP15-B21-02 | 水资源、水环境、水生态统筹治理 | 环境质量提升 | none | no_asset | — | 专栏21-02 | verified |
| FYP15-B21-03 | 土壤污染源头防控和治理 | 环境质量提升 | none | no_asset | — | 专栏21-03 | verified |
| FYP15-B21-05 | 危险废物重点管控 | 环境质量提升 | none | no_asset | — | 专栏21-05 | verified |
| FYP15-B21-06 | 新污染物协同治理 | 环境质量提升 | none | no_asset | — | 专栏21-06 | verified |
| FYP15-B22-01 | “三北”工程六期 | 生态保护修复 | none | no_asset | — | 专栏22-01 | verified |
| FYP15-B22-02 | 青藏高原生态屏障区生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-02 | verified |
| FYP15-B22-03 | 长江重点生态区生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-03 | verified |
| FYP15-B22-04 | 南方丘陵山地带生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-04 | verified |
| FYP15-B22-05 | 海岸带生态保护和修复 | 生态保护修复 | none | no_asset | — | 专栏22-05 | verified |
| FYP15-B22-06 | 自然保护地体系建设与野生动植物保护 | 生态保护修复 | none | no_asset | — | 专栏22-06 | verified |
| FYP15-B23-01 | 粮食储备 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-01 | verified |
| FYP15-B23-02 | 油气勘探开发和储备 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-02 | verified |
| FYP15-B23-03 | 煤制油气基地 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-03 | verified |
| FYP15-B23-04 | 新一轮找矿突破 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-04 | verified |
| FYP15-B23-05 | 战略物资储备和应急救援 | 重点领域安全保障能力提升 | none | no_asset | — | 专栏23-05 | verified |

### missing_baseline（25）· 有审计或协议资产，缺可复算基线/公开基准

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-01 | 高端新材料 | 产业基础能力和竞争力提升 | tool | missing_baseline | [materials-ria-audit](https://github.com/yimeng2026/materials-ria-audit)、[garden-matfalsify](https://github.com/yimeng2026/garden-matfalsify)、[garden-templates](https://github.com/yimeng2026/garden-templates) | 专栏2-01 | verified |
| FYP15-B03-02 | 具身智能 | 新产业新赛道培育发展 | protocol | missing_baseline | [garden-sim2real](https://github.com/yimeng2026/garden-sim2real) | 专栏3-02 | verified |
| FYP15-B03-09 | 脑机接口 | 新产业新赛道培育发展 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏3-09 | verified |
| FYP15-B03-10 | 高端医疗器械 | 新产业新赛道培育发展 | protocol | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit) | 专栏3-10 | verified |
| FYP15-B07-04 | 数据基础设施 | 新型基础设施建设 | tool | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-opendata-test](https://github.com/yimeng2026/garden-opendata-test) | 专栏7-04 | verified |
| FYP15-B08-01 | 人工智能 | 前沿科技攻关 | tool | missing_baseline | [garden-contamination](https://github.com/yimeng2026/garden-contamination)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-baserate](https://github.com/yimeng2026/garden-baserate)、[garden-xai-falsify](https://github.com/yimeng2026/garden-xai-falsify)、[garden-claimcheck](https://github.com/yimeng2026/garden-claimcheck) | 专栏8-01 | verified |
| FYP15-B08-02 | 量子科技 | 前沿科技攻关 | doc | missing_baseline | [garden-qsafe-edge](https://github.com/yimeng2026/garden-qsafe-edge) | 专栏8-02 | verified |
| FYP15-B08-04 | 生命科学与生物技术 | 前沿科技攻关 | tool | missing_baseline | [flora-vcell-audit](https://github.com/yimeng2026/flora-vcell-audit)、[drug-line](https://github.com/yimeng2026/drug-line)、[sylva-vea](https://github.com/yimeng2026/sylva-vea)、[sylva-sva](https://github.com/yimeng2026/sylva-sva)、[garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify) | 专栏8-04 | verified |
| FYP15-B08-05 | 脑科学与类脑研究 | 前沿科技攻关 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏8-05 | verified |
| FYP15-B09-04 | 科技基础条件平台 | 创新基础能力提升 | tool | missing_baseline | [garden-benchmark](https://github.com/yimeng2026/garden-benchmark)、[garden-opendata-test](https://github.com/yimeng2026/garden-opendata-test)、[garden-null-registry](https://github.com/yimeng2026/garden-null-registry) | 专栏9-04 | verified |
| FYP15-B12-05 | 农村现代生活条件补短板 | 农业农村现代化建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏12-05 | verified |
| FYP15-B13-02 | 宜居安居水平提升 | 城市更新和都市圈建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏13-02 | verified |
| FYP15-B13-04 | 都市圈城际通勤效率提升 | 城市更新和都市圈建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏13-04 | verified |
| FYP15-B14-02 | 文艺精品创作引导扶持 | 社会主义文化繁荣发展 | tool | missing_baseline | [bloom-scores](https://github.com/yimeng2026/bloom-scores)、[score-universal-ir](https://github.com/yimeng2026/score-universal-ir)、[seam-audit](https://github.com/yimeng2026/seam-audit) | 专栏14-02 | verified |
| FYP15-B15-01 | 基础教育扩优提质 | 高质量教育体系建设 | tool | missing_baseline | [urban-rural-cluster-sim](https://github.com/yimeng2026/urban-rural-cluster-sim) | 专栏15-01 | verified |
| FYP15-B16-01 | 公共卫生能力建设 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-01 | verified |
| FYP15-B16-02 | 优质医疗服务提升 | 健康中国建设 | protocol | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[sylva-ctia](https://github.com/yimeng2026/sylva-ctia)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit) | 专栏16-02 | verified |
| FYP15-B16-03 | 医疗卫生强基 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-03 | verified |
| FYP15-B16-04 | 国家医学中心建设 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter) | 专栏16-04 | verified |
| FYP15-B16-05 | 重点人群医疗服务补短板 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏16-05 | verified |
| FYP15-B16-06 | 中医药传承创新 | 健康中国建设 | doc | missing_baseline | [evidence-schema](https://github.com/yimeng2026/evidence-schema)、[garden-cea](https://github.com/yimeng2026/garden-cea) | 专栏16-06 | verified |
| FYP15-B20-01 | 重点行业领域节能降碳 | 碳达峰碳中和 | protocol | missing_baseline | [petro-templates](https://github.com/yimeng2026/petro-templates)、[petro-crosswalk](https://github.com/yimeng2026/petro-crosswalk) | 专栏20-01 | verified |
| FYP15-B20-06 | 碳达峰碳中和基础能力提升 | 碳达峰碳中和 | protocol | missing_baseline | [petro-templates](https://github.com/yimeng2026/petro-templates)、[petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling)、[garden-forecast-null](https://github.com/yimeng2026/garden-forecast-null) | 专栏20-06 | verified |
| FYP15-B21-04 | 固体废物综合治理 | 环境质量提升 | tool | missing_baseline | [petro-plastic-recycling](https://github.com/yimeng2026/petro-plastic-recycling) | 专栏21-04 | verified |
| FYP15-B23-06 | 灾害监测预报体系 | 重点领域安全保障能力提升 | protocol | missing_baseline | [garden-forecast-null](https://github.com/yimeng2026/garden-forecast-null) | 专栏23-06 | verified |

### missing_data（13）· 有骨架，缺真实数据或实验条件

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B02-02 | 基础零部件和元器件 | 产业基础能力和竞争力提升 | protocol | missing_data | [garden-vo2](https://github.com/yimeng2026/garden-vo2)、[garden-memristor](https://github.com/yimeng2026/garden-memristor)、[garden-nv-char](https://github.com/yimeng2026/garden-nv-char) | 专栏2-02 | verified |
| FYP15-B02-05 | 高端仪器仪表 | 产业基础能力和竞争力提升 | protocol | missing_data | [garden-nv-char](https://github.com/yimeng2026/garden-nv-char) | 专栏2-05 | verified |
| FYP15-B03-01 | 集成电路 | 新产业新赛道培育发展 | protocol | missing_data | [garden-memristor](https://github.com/yimeng2026/garden-memristor)、[garden-vo2](https://github.com/yimeng2026/garden-vo2)、[garden-benchmark](https://github.com/yimeng2026/garden-benchmark)、[garden-entropy-protocol](https://github.com/yimeng2026/garden-entropy-protocol) | 专栏3-01 | verified |
| FYP15-B03-03 | 生物制造 | 新产业新赛道培育发展 | doc | missing_data | [garden-cea](https://github.com/yimeng2026/garden-cea)、[flora-vcell-audit](https://github.com/yimeng2026/flora-vcell-audit) | 专栏3-03 | verified |
| FYP15-B03-08 | 绿色氢能 | 新产业新赛道培育发展 | tool | missing_data | [petro-green-h2-nh3](https://github.com/yimeng2026/petro-green-h2-nh3)、[petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling)、[petro-saf](https://github.com/yimeng2026/petro-saf) | 专栏3-08 | verified |
| FYP15-B05-02 | “沙戈荒”等新能源基地 | 新型能源体系建设 | tool | missing_data | [petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling) | 专栏5-02 | verified |
| FYP15-B07-01 | 全国一体化算力网 | 新型基础设施建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter) | 专栏7-01 | verified |
| FYP15-B08-06 | 重大疾病防治与创新药研发 | 前沿科技攻关 | tool | missing_data | [drug-line](https://github.com/yimeng2026/drug-line)、[sylva-ctia](https://github.com/yimeng2026/sylva-ctia)、[garden-medfalsify](https://github.com/yimeng2026/garden-medfalsify)、[garden-imaging-audit](https://github.com/yimeng2026/garden-imaging-audit)、[evidence-schema](https://github.com/yimeng2026/evidence-schema) | 专栏8-06 | verified |
| FYP15-B13-01 | 地下管网建设改造 | 城市更新和都市圈建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter)、[ai-revit-refactored](https://github.com/yimeng2026/ai-revit-refactored) | 专栏13-01 | verified |
| FYP15-B13-03 | 老旧街区厂区改造 | 城市更新和都市圈建设 | tool | missing_data | [garden-openbim-adapter](https://github.com/yimeng2026/garden-openbim-adapter)、[ai-revit-refactored](https://github.com/yimeng2026/ai-revit-refactored) | 专栏13-03 | verified |
| FYP15-B20-03 | 零碳园区和零碳运输走廊建设 | 碳达峰碳中和 | tool | missing_data | [petro-ptx-modeling](https://github.com/yimeng2026/petro-ptx-modeling) | 专栏20-03 | verified |
| FYP15-B20-04 | 循环经济助力降碳 | 碳达峰碳中和 | tool | missing_data | [petro-plastic-recycling](https://github.com/yimeng2026/petro-plastic-recycling)、[petro-co2-utilization](https://github.com/yimeng2026/petro-co2-utilization)、[petro-metal-fuel](https://github.com/yimeng2026/petro-metal-fuel) | 专栏20-04 | verified |
| FYP15-B20-05 | 非二氧化碳温室气体减排 | 碳达峰碳中和 | tool | missing_data | [petro-mda](https://github.com/yimeng2026/petro-mda) | 专栏20-05 | verified |

## 6. 未核验条目（13，不计入 109）

条目存在于《纲要》终稿专栏，但未在官方 109 项枚举中找到位置；是否计入 109 待核。

| id | 条目 | 专栏 | 成熟度 | 能力缺口 | 关联仓 | 来源定位 | 状态 |
|---|---|---|---|---|---|---|---|
| FYP15-B10-01 | “人工智能+”科学技术 | “人工智能+”行动 | tool | missing_baseline | [garden-contamination](https://github.com/yimeng2026/garden-contamination)、[garden-leakcheck](https://github.com/yimeng2026/garden-leakcheck)、[garden-baserate](https://github.com/yimeng2026/garden-baserate) | 专栏10-01 | unverified |
| FYP15-B10-02 | “人工智能+”产业发展 | “人工智能+”行动 | none | no_asset | — | 专栏10-02 | unverified |
| FYP15-B10-03 | “人工智能+”消费提质 | “人工智能+”行动 | none | no_asset | — | 专栏10-03 | unverified |
| FYP15-B10-04 | “人工智能+”民生福祉 | “人工智能+”行动 | none | no_asset | — | 专栏10-04 | unverified |
| FYP15-B10-05 | “人工智能+”治理能力 | “人工智能+”行动 | none | no_asset | — | 专栏10-05 | unverified |
| FYP15-B10-06 | “人工智能+”全球合作 | “人工智能+”行动 | none | no_asset | — | 专栏10-06 | unverified |
| FYP15-B11-01 | 海南自由贸易港 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-01 | unverified |
| FYP15-B11-02 | 自由贸易试验区 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-02 | unverified |
| FYP15-B11-03 | 边境合作平台 | 对外开放平台功能提升 | none | no_asset | — | 专栏11-03 | unverified |
| FYP15-B18-01 | 重点群体就业支持 | 就业促进与服务提升 | none | no_asset | — | 专栏18-01 | unverified |
| FYP15-B18-02 | “技能照亮前程”培训行动 | 就业促进与服务提升 | none | no_asset | — | 专栏18-02 | unverified |
| FYP15-B18-03 | 就业公共服务提质 | 就业促进与服务提升 | none | no_asset | — | 专栏18-03 | unverified |
| FYP15-B18-04 | 创业带动就业效能提升 | 就业促进与服务提升 | none | no_asset | — | 专栏18-04 | unverified |

## 7. 条目备注（60）

| id | 备注 |
|---|---|
| FYP15-B02-01 | materials-ria-audit 提供材料主张的确定性判据与已核验案例；garden-matfalsify 提供「提议→约束→匹配随机零模型→判 null」流水线；garden-templates 提供材料域模板。三者均为审计/证伪资产，缺材料本体的可复算性能基准与实测数据。 |
| FYP15-B02-02 | 三条器件线对应条目中「传感类、功能材料类、光电类基础元器件」的器件原型与测量方法；garden-registry 记 G2/G3/G4 为 waiting_data。轴承/齿轮/液压/丝杠等零部件方向无资产。 |
| FYP15-B02-03 | onefact、seam-audit 属开发工具，不构成基础软件或工业软件资产，未计入。 |
| FYP15-B02-05 | garden-nv-char 交付 NV 色心测量规程（校准线→正向模型→伪影分离→不可测清单），与条目中「量子计量、原位计量」方向相邻；属测量方法学而非仪器研制，--dual-csv 需实测双峰数据。 |
| FYP15-B03-01 | 器件级（存算一体候选）预注册与阶段门已立；garden-benchmark 提供仿真-实测对齐的公开数据格式与对齐协议；garden-entropy-protocol 提供熵源/PUF 评估判据。均为仿真与协议侧，无制造与实测器件数据。 |
| FYP15-B03-02 | 条目含「具身智能实训场、虚实融合协同训练」；garden-sim2real 规定 sim-real 差距必须在未参与标定的留出条件上单独量化，可作实训场保真度判据。本团队无实训场数据与基准。 |
| FYP15-B03-03 | garden-cea 为受控环境连续流生物制造的概念设计与迁移路线文档，自述「无实验室、无中试，产率/成本为文献外推未实测」；flora-vcell-audit 提供对菌株/产率类宣称的第三方审计机。 |
| FYP15-B03-04 | P 系能源线未覆盖电化学电池；garden-device-briefs 为自供能器件专利交底模板，不构成电池资产。 |
| FYP15-B03-08 | petro-green-h2-nh3 提供绿氢/绿氨 LCOA 蒙特卡洛 + Halton 独立复算（evidence 记 numerically_reproduced，data/ 为占位参数 params.example.json）；petro-ptx-modeling 提供系统级建模与平准成本锚；petro-saf 覆盖可持续航空燃料多路线 LCA/TEA。缺真实成本与效率数据。 |
| FYP15-B03-09 | evidence-schema docs/15 把脑机接口登记为审计钩子（默认 verdict=NOT-YET-AUDITED），docs/18 留有 BCI 案例；无 BCI 专属基准、数据或解码复算资产。 |
| FYP15-B03-10 | evidence-schema docs/15 登记高端医疗器械审计钩子（械字号/临床评价/性能锚点），docs/21 留器械报告；garden-imaging-audit 提供影像 AI 主张的可证伪审计协议与复算脚本。无器械本体或注册数据。 |
| FYP15-B05-01 | petro-ptx-modeling 的系统级建模与平准成本锚可作方法迁移候选，但无水电/水风光基地专属资产，未计入 related_repos。 |
| FYP15-B05-02 | 可复用系统级建模、平准成本锚与可证伪判据（含可复算脚手架）；data/ 为占位参数，无基地实测出力与成本数据。 |
| FYP15-B05-03 | 同 B05-01，仅方法迁移候选，未计入 related_repos。 |
| FYP15-B06-01 | urban-rural-cluster-sim 的实证案例含新安江与潮白河跨省生态补偿（补偿机制而非水文/防洪模型），未计入。 |
| FYP15-B07-01 | garden-openbim-adapter 的 75 套可审计 IFC 工程模块含 PACK-04 数据中心微模块、PACK-40 数据中心液冷、PACK-72 数据中心冷源站、PACK-58 通信机房（往返一致 + IDS 合规双绿），属机房侧交付资产；无算力调度与网络资产。 |
| FYP15-B07-04 | 数据可核验侧资产：evidence-schema 的 SHA-256 快照格式与零依赖校验器、garden-leakcheck 泄露检查、garden-opendata-test 公开数据零模型实测；不构成数据流通或开放平台基础设施。 |
| FYP15-B08-01 | 资产集中在评测纪律与主张审计（13-gram 污染检查、泄露前置门、基率平原 PPV 复算、XAI 忠实性扰动对照、引文-主张核对），不在模型研发；缺与本条目对应的公开评测基准集。 |
| FYP15-B08-02 | garden-qsafe-edge 是「QRNG + 后量子密码（PQC）+ NPU」边缘一体机的选型与延迟/成本决策模型，输入带来源分级（A/B/C）、C 级媒体推演禁止进入结论；与量子计算/量子通信研发不是同一任务，仅作相邻资产登记。 |
| FYP15-B08-04 | 审计与基线层：虚拟细胞审计、变异效应与剪接变异审计（不跑模型权重，只用公开分数与标签）、drug-line 的 ADMET 零模型/朴素基线、医学主张零模型协议。无湿实验与自有数据。 |
| FYP15-B08-05 | 仅 evidence-schema docs/15 的审计钩子登记与 docs/18 的 BCI 案例；无脑科学数据或模型资产。 |
| FYP15-B08-06 | drug-line 已跑通预注册→快照→零模型→朴素基线→RIA 审计，结论上限 L2（计算预测）；sylva-ctia 为临床试验完整性审计原型；L3 外部验证与 L4 湿实验未做。 |
| FYP15-B09-04 | 三仓是「公开基准集 + 公开数据零模型实测 + 负结果/零模型登记」的开源对应物，与科技基础条件平台的数据与基准共享职能相邻；未与任何国家平台对接。 |
| FYP15-B10-01 | 评测纪律资产可复用；本条目是否计入 109 待核（见 status）。 《纲要》终稿专栏 10「“人工智能+”行动」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B10-02 | 《纲要》终稿专栏 10「“人工智能+”行动」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B10-03 | 《纲要》终稿专栏 10「“人工智能+”行动」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B10-04 | 《纲要》终稿专栏 10「“人工智能+”行动」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B10-05 | 《纲要》终稿专栏 10「“人工智能+”行动」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B10-06 | 《纲要》终稿专栏 10「“人工智能+”行动」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B11-01 | 《纲要》终稿专栏 11 含 5 条，官方 109 项枚举只收「边境口岸」「中欧（亚）班列集结中心」2 条；本条是否计入 109 待核，不计入 109 统计。 |
| FYP15-B11-02 | 《纲要》终稿专栏 11 含 5 条，官方 109 项枚举只收「边境口岸」「中欧（亚）班列集结中心」2 条；本条是否计入 109 待核，不计入 109 统计。 |
| FYP15-B11-03 | 《纲要》终稿专栏 11 含 5 条，官方 109 项枚举只收「边境口岸」「中欧（亚）班列集结中心」2 条；本条是否计入 109 待核，不计入 109 统计。 |
| FYP15-B12-05 | urban-rural-cluster-sim 以城乡发展模式与城市群动态仿真为主，含撤点并校、收缩城市、韧性网络与县域面板审计工具包；与农村生活条件补短板的县域治理相邻，但无农村基础设施专属模型与数据。 |
| FYP15-B13-01 | garden-openbim-adapter 的 PACK-48 城市综合管廊、PACK-60 市政排水泵站、PACK-43 给水处理厂、PACK-14 污水处理站属同类模块（IR→IFC 往返一致 + IDS 合规双绿）；ai-revit-refactored 为 Revit 侧实现，缺 Windows+Revit 实机一律记 NOT_VERIFIED。无管网普查数据与改造量核算。 |
| FYP15-B13-02 | 以收缩城市、韧性城市冗余设计与撤点并校实证修正为主，提供城市层级仿真与留出验证；不覆盖危旧房/老旧小区改造的工程量与成本核算。 |
| FYP15-B13-03 | 复用 BIM-IR 语义核与往返一致审计做改造前后模型一致性核验；无街区/厂区存量数据。 |
| FYP15-B13-04 | 仓内含真实通行时间脚本与城市群/都市圈动态仿真；无城际铁路与市域列车运行数据。 |
| FYP15-B14-02 | 音乐线已形成可复现制作与留痕链：bloom-scores 十四套件（MIDI + 总谱 PDF + 制作报告）、score-universal-ir 无损编解码与校验、seam-audit 把分块拼接的接缝变成可数判据；仅覆盖音乐门类，缺影视/戏剧/文学资产与跨门类基准。 |
| FYP15-B14-04 | garden-archive-decision 是冷归档介质 TCO/寿命决策模型（数据长期保存），与文物修复、考古与展示无直接关系，未计入。 |
| FYP15-B15-01 | 仓内含撤点并校（2001–2011）实证与教育预警判据（在校生降幅→撤并系数>2、上学时长>0.5h），并有县域教育资源审计教程；属布局与预警模型，不覆盖教学质量与学位供给核算。 |
| FYP15-B16-01 | evidence-schema docs/15 把「健康中国建设（7 项）」整体登记为审计钩子（机构事实真≠科研产出可信），默认 verdict=NOT-YET-AUDITED。 |
| FYP15-B16-02 | 临床试验完整性审计 + 影像 AI 主张审计协议 + docs/15 钩子；无医疗服务量与质量数据。 |
| FYP15-B16-03 | 同 B16-01，docs/15 钩子登记。 |
| FYP15-B16-04 | 审计钩子（docs/15）+ 医学建筑侧模块（PACK-06 洁净手术室、PACK-67 ICU、PACK-46 放射治疗中心、PACK-13 消毒供应中心等，往返 + IDS 双绿）；无医学中心运营与临床数据。 |
| FYP15-B16-05 | 同 B16-01，docs/15 钩子登记。 |
| FYP15-B16-06 | docs/15 钩子覆盖中医药成效指标；garden-cea 含「高值中药材植物工厂」迁移文档，属概念设计且自述未实测。 |
| FYP15-B17-03 | 服务能力宣称可用 evidence-schema docs/15 的医疗审计钩子，但本团队无养老/托育服务资产，未计入 related_repos。 |
| FYP15-B18-01 | 《纲要》终稿专栏 18「就业促进与服务提升」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B18-02 | 《纲要》终稿专栏 18「就业促进与服务提升」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B18-03 | 《纲要》终稿专栏 18「就业促进与服务提升」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B18-04 | 《纲要》终稿专栏 18「就业促进与服务提升」在官方 109 项枚举（新华社图解 2026-03-06）中不存在；是否计入 109 待核，不计入 109 统计。 |
| FYP15-B20-01 | P 系能源化工域模板（预注册/阶段门/失效模式/对照设计/数据纪律）与六轴跨线映射表可作节能降碳主张的证据分级与失效模式框架；缺行业级能耗与碳排基准数据。 |
| FYP15-B20-03 | 系统级建模 + 平准成本锚 + 可证伪判据可复用于园区级方案比选；无园区与走廊实测数据。 |
| FYP15-B20-04 | 三仓分别给出废塑料热解油提质+质量规格+LCA（tools/pyrolysis_mass.py 纯 stdlib 蒙特卡洛，evidence 记 executed）、CO2→甲醇/C2+ 开放数据+统一测试标准+TEA（tools/methanol_lcox.py + Halton 独立复算，evidence 记 numerically_reproduced）、金属燃料闭环还原 LCA/TEA（tools/metal_lcoe.py + Halton 独立复算，evidence 记 numerically_reproduced）。三仓均为 building 状态；petro-co2-utilization 的 data/ 为占位参数 params.example.json，缺可公开引用的真实工艺参数与本地化清单数据。 |
| FYP15-B20-05 | petro-mda 覆盖甲烷无氧芳构化（催化剂连续再生 + 动力学/寿命数据集），可复算件为 tools/mda_yield.py 蒙特卡洛 + Halton 独立复算，evidence 记 numerically_reproduced；属甲烷利用而非减排核算，缺减排量核算与监测数据。 |
| FYP15-B20-06 | 模板与可证伪判据 + 预测类主张零模型协议（须先跑赢 persistence/seasonal_naive/drift）可作碳排放预测主张的准入判据；缺与官方口径对齐的公开基准。 |
| FYP15-B21-04 | 废塑料热解油集中提质+质量规格+LCA 与固废资源化相邻；仓内为热解质量平衡的固定种子蒙特卡洛与一次运行结果（evidence 记 executed），缺固废产生量与处置口径的公开基准。 |
| FYP15-B23-02 | P 系定位为石油替代，与油气勘探开发储备是替代关系而非同一任务，未计入。 |
| FYP15-B23-03 | petro-lignin-aromatics（木质素→BTX/酚/PTA）与 petro-mda（甲烷芳构化）为替代路线，可作对照，未计入 related_repos。 |
| FYP15-B23-06 | 预测类主张零模型协议可作灾害预测宣称的准入判据；无灾害监测数据与预报模型。 |

## 8. 词表

| 字段 | 取值 | 含义 |
|---|---|---|
| maturity | none | 无对应资产 |
| maturity | doc | 仅有文档/案例/审计钩子登记 |
| maturity | protocol | 有可 fork 的协议/模板/判据，无本条目专属数据 |
| maturity | tool | 有可运行工具/脚本/可复算证据 |
| maturity | baseline | 有可复算基线或公开基准集 |
| capability_gap | no_asset | 本团队无对应资产（完全空白） |
| capability_gap | missing_protocol | 缺可证伪判据/协议 |
| capability_gap | missing_baseline | 有审计或协议资产，缺可复算基线/公开基准 |
| capability_gap | missing_data | 有骨架，缺真实数据或实验条件 |
| capability_gap | no_gap_identified | 现有资产可直接复用，未识别出结构性缺口 |
| evidence_grade | generated | 条目已登记，尚未核到官方 109 项计数中的位置 |
| evidence_grade | executed | 工具真实运行：下载官方 PDF→抽取文本层→逐条比对，回执见 data/box_items.json |
| evidence_grade | machine_checked | 本仓不使用（自算回执无外部 attestation，按 evidence-schema 不变量 4 上限为 executed） |
| status | verified | 条目标题与定位已在《纲要》终稿文本层核到，且被官方 109 项枚举收录（方面归属已核） |
| status | unverified | 条目在《纲要》终稿专栏中存在，但未在官方 109 项枚举中找到位置；是否计入 109 待核，不计入 109 统计 |

## 9. 复现命令

```bash
python3 tools/build_map.py --check          # 校验已提交产物与数据一致（CI）
python3 tools/verify_sources.py --check     # 条目标题与定位对照 data/box_items.json
python3 tools/verify_sources.py --pdf /path/to/fyp15.pdf   # 可选：从官方 PDF 重抽并比对回执
python3 -m pytest -q
```
