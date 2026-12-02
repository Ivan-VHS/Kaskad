<div align="center">
  <img src="assets/kaskad-jade-atlas.svg" alt="Kaskad 翡翠数学图谱" width="100%" />
  <p><strong>数学 · 定义 · 证明</strong></p>
  <p><sub>K3 核心 · 独立研究计划 · 可追溯证据</sub></p>
</div>

<p align="center">
  <a href="docs/INDEX.md">研究资料地图</a> ·
  <a href="site/index.html">网页图谱</a> ·
  <a href="docs/VYUNENKO_THEORY.md">V'yunenko Theory</a> ·
  <a href="docs/JADE_ATLAS_STYLE.md">视觉规范</a>
</p>

# Kaskad

**让数学可追溯：从最初的定义，到证明能够抵达的边界。**

Kaskad 是一个持续发展的数学研究体系。理论、定义、公理、猜想、证明、反例与计算证据构成一个相互关联、可供检查的系统。每个对象都有上下文，每项主张都有前提与状态，每条依赖关系都有可追溯的依据。

<table>
  <tr>
    <td width="34%"><strong>数学核心</strong><br/>V'yunenko Theory · K3 · 独立研究计划</td>
    <td width="33%"><strong>K3 规范</strong><br/><code>B = 1000</code> · 精确整数语义</td>
    <td width="33%"><strong>科学严谨性</strong><br/>逐项主张状态 · 证明依赖 · 验证边界</td>
  </tr>
</table>

<p align="center">
  <strong>Apache-2.0</strong> · <strong>RU / EN / UK / 中文</strong> · <strong>Cascade Edition 1.0.0</strong>
</p>

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

<details>
  <summary><strong>目录</strong></summary>

  - [1. 研究体系](#overview)
  - [2. K3 规范核心](#k3-core)
  - [3. 主张与证据状态](#claim-status)
  - [4. 从哪里开始](#research-map)
  - [5. 计算可复现性](#reproducibility)
  - [6. 仓库架构](#repository-layout)
  - [7. 来源与引用](#citation)
  - [8. 治理与许可证](#governance)
</details>

<a id="overview"></a>
## 1. 研究体系

Kaskad 以 **V'yunenko Theory** 和 **K3 系统**为核心，同时包含独立数学研究计划、形式化研究工具、主张登记库和编辑出版体系。

- **K3 规范核心。** 以 1000 为基数的位值系统，具有规范系数、严格语法、算术和明确语义。
- **V'yunenko Theory。** 汇集定义、公式、适用范围、经典对应关系和开放问题的研究体系。
- **独立研究计划。** Gauss Sea、K3-Ω、CV-1 等方向保留各自的签名、前提和证明义务；未经明确的数学映射，不会被合并为同一个公理系统。
- **登记库与图谱。** 主张、证明、反例和依赖关系拥有独立标识及可追溯联系。
- **经典数学对照。** Crosswalk 文档区分与既有结果的一致、特殊化、新定义以及尚未证明的类比。
- **计算证据。** 参考向量、有限检查和可复现实验只支持实际检查过的情形与范围。
- **数学文库。** 编辑版本引用规范来源，不另行创建与理论相竞争的版本。

### 仓库功能模型

KASKAD-RFM 通过二十个坐标描述仓库功能：类型化能力、依赖关系、资源约束、实现状态和多维完整性向量。在当前模型版本中，所有坐标均为 `PARTIAL`，参数配置为 `UNASSESSED`。这是对模型状态的描述，并不表示实现已经完成。

[数学规范](docs/REPOSITORY_FUNCTIONAL_MATHEMATICS.md) · [机器可读模型](docs/REPOSITORY_FUNCTIONAL_MODEL.v1.json) · [JSON Schema](schemas/kaskad-repository-functional-model.v1.schema.json)

<a id="k3-core"></a>
## 2. K3 规范核心

系统基数为：

$$
B = 1000 = 10^3 = 2^3\cdot5^3,
\qquad
D_B = \{0,1,\ldots,999\}.
$$

有限系数序列及其数值定义为：

$$
a=(a_0,\ldots,a_m),\quad a_i\in D_B,
\qquad
\operatorname{Val}_{K3}(a)=\sum_{i=0}^{m}a_iB^i.
$$

**以下约定必须严格区分：**

| 对象 | 规范含义 |
|---|---|
| `B` | 数值基数 (1000) |
| `k` | 相邻数位组之间的词法分隔符；不是基数、乘数或数字 |
| `S_B` | 单独定义的位置移位算子 |
| `a_i` | 位置 `i` 的系数；规范形式满足 0 ≤ a_i ≤ 999 |

系数向量按从最低位到最高位的顺序索引；文本数位组按从最高位到最低位的顺序书写。例如，`50k0k` 的系数序列为 `(0, 0, 50)`，其值为 `50 × 1000² = 50,000,000`。符号 `k` 只用于分隔数位组。

严格语法、K3-PAD/K3-RAW 模式、位置移位和结构语义见 [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)及相关文档。未经审查并版本化的规范变更，不得为 `k` 引入新含义，不得更换基数或修改规范化规则。

**核心规范：** [KASKAD Mathematical-Computational Core](docs/KASKAD_MATHEMATICAL_COMPUTATIONAL_CORE.md) — K3 模型、公式、定义域、不变量和计算架构。

**研究扩展：** [Logarithmic Cascade Response Model Φ](docs/KASKAD_LOGARITHMIC_CASCADE_PHI_MODEL.md) — 具有独立前提和状态的模型；纳入研究体系并不意味着它已成为公认理论。

<a id="claim-status"></a>
## 3. 主张与证据状态

Kaskad 不使用单一颜色、徽章或百分比来代表可信度。状态属于具体主张、其前提以及已识别的来源版本。

| 类别 | 含义 |
|---|---|
| 公理 / 定义 | 起始命题或对象的精确定义；本身并不等于定理 |
| 假设 | 特定结论所依赖的条件 |
| 引理 / 定理 / 推论 | 具有明确范围、量词、依赖和证明的已证明结果 |
| 猜想 | 尚未解决的主张；检查本身不会自动将其变成定理 |
| 反例 | 反驳某个拟议一般命题的合法对象 |
| 有限穷尽验证 | 覆盖明确指定的整个有限定义域的检查 |
| 计算 / 经验观察 | 特定计算或测量规程的结果 |
| 数值估计 / 启发式 | 需要说明精度和适用边界的近似或搜索方法 |

以下状态轴相互独立并行维护：

- **数学状态：** 形式化表述、证明、独立证明审查和形式化证明检查。
- **计算状态：** 程序规范、在特定修订版上执行、穷尽验证和独立复现。
- **工程状态：** 实现阶段及已验证的一致性范围。
- **外部科学评价：** 预印本、投稿、同行评审出版和独立使用。
- **机构与法律状态：** 仅记录有文件依据的事实。

测试通过不等于证明。CI 只能确认特定 commit 上实际执行的检查。只有在完整穷尽相关有限定义域，并且检查谓词与主张完全一致时，有限枚举才能证明相应的一般命题。

权威方法文件：[形式认识论与证明框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)、[科学数学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)、[开发状态](docs/DEVELOPMENT_STATUS.md)。

<a id="research-map"></a>
## 4. 从哪里开始

| 路径 | 文档 |
|---|---|
| 主导航 | [数学资料地图](docs/INDEX.md) · [文档索引](docs/README.md) |
| 规范理论 | [V'yunenko Theory](docs/VYUNENKO_THEORY.md) · [K3 语法](docs/K3_CANONICAL_SYNTAX.md) |
| 主张与边界 | [K3 主张登记库](docs/K3_CLAIM_REGISTRY.json) · [反例与适用边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) |
| 证明与方法论 | [形式认识论](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [科学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) |
| 独立研究计划 | [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md) · [经典数学对照](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md) |
| 整合与治理 | [中央整合机制](docs/KASKAD_CENTRAL_CONSOLIDATION.md) · [开发状态](docs/DEVELOPMENT_STATUS.md) |
| 编辑出版 | [数学文库](book/README.md) |

[打开 Kaskad 网页图谱](site/index.html)可查看独立的可视化展示。规范数学文本和主张状态仍以源文档及登记库为准。

<a id="reproducibility"></a>
## 5. 计算可复现性

仓库包含有限参考向量、测试、数据模式和辅助工具。它们只能支持已明确规定且实际检查过的范围，并不能证明整个数学理论。

`src/kaskad_k3/` 包、Python 测试和部分脚本作为迁移期间的 **legacy/bootstrap** 兼容材料保留。以下命令只运行现有参考测试集：

~~~bash
PYTHONPATH=src python -m unittest discover -s tests -v
~~~

这不能证明迁移已完成、production runtime 已存在，也不能证明任何数学主张。配置了 workflow 并不代表它已经通过当前修订版的检查；实际验证边界记录在 [DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)。

根据仓库约定，新的可执行辅助逻辑应使用 **Reaper** 或 **Pytyliki** 开发。不得新增 Python/JavaScript 验证器、生成器、测试、构建逻辑或运行时依赖。只有在替代工具保持已验证结果、标识符、链接、依赖和 provenance 后，才能淘汰 legacy 工具。

数值结果和基准测试必须附带代码修订版、参数、数据、测量方法、硬件和误差边界。本 README 不发布未经验证的性能数字。

<a id="repository-layout"></a>
## 6. 仓库架构

仓库将规范数学来源、研究资料、计算证据和辅助工具分开组织。

~~~text
Kaskad/
├── docs/              # 规范理论、方法论、登记库和导航
├── schemas/           # 机器可读契约的 JSON Schema
├── tests/             # 参考/一致性测试和参考向量
├── scripts/           # 现有验证与图生成工具
├── src/kaskad_k3/     # Legacy/bootstrap 参考包
├── formal/            # 形式化资料
├── research/          # 独立研究方向
├── book/              # 编辑出版的数学文库
├── site/              # 网页图谱和本地样式
├── assets/            # 本地 SVG 插图
├── federation/        # 生态系统关联资料
├── project-contract.json
├── quality-mathematics.json
└── quality-computation.json
~~~

完整的边界与依赖地图见 [REPOSITORY_ARCHITECTURE.md](docs/REPOSITORY_ARCHITECTURE.md)。理论不会在书籍或视觉版本中重复定义；派生材料必须回链到规范来源。

### 生态系统关联

[Reaper](https://github.com/Ivan-VHS/Reaper)、[Pytyliki](https://github.com/Ivan-VHS/Pytyliki)、[DAK](https://github.com/Ivan-VHS/DAK)、[OPlague](https://github.com/Ivan-VHS/OPlague) 和 [VentuSample](https://github.com/Ivan-VHS/VentuSample) 可以通过明确描述的类型化数学模型和 crosswalk 文档与 Kaskad 建立关联。这种关联本身不会产生软件集成或运行时依赖。

Kaskad 仍是独立的数学仓库。描述潜在桥接关系不代表桥接已经实现。

<a id="citation"></a>
## 7. 来源与引用

仓库引用信息位于：

- [CITATION.cff](CITATION.cff) — 机器可读引用元数据；
- [CITATION.bib](CITATION.bib) — BibTeX 记录；
- [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) — 作者身份、来源链和第三方材料。

截至本 README 修订时，仓库尚未获得 DOI 或 arXiv 标识符。没有确证来源时，不得声称已获得这些标识符，也不得声称已正式发表或经过外部同行评审。

<a id="governance"></a>
## 8. 治理、安全与许可证

提交修改前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题按 [SECURITY.md](SECURITY.md) 处理。作者身份、引用和第三方材料遵循[来源与归属政策](docs/ATTRIBUTION_AND_RIGHTS.md)。

仓库采用 [Apache License 2.0](LICENSE)。该许可证按其条款适用于仓库材料，但不替代对第三方数学成果的署名与引用。

---

<p align="center">
  <strong>基础求精确。研究求一致。证明求诚实。计算求可复现。</strong>
</p>
