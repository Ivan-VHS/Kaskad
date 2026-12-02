<div align="center">
  <img src="assets/kaskad-jade-atlas.svg" alt="Kaskad 翡翠数学图谱" width="100%" />
  <p><strong>数学 · 定义 · 证明</strong></p>
  <p><sub>V'YUNENKO 理论 · 独立研究计划 · 可追溯证据</sub></p>
</div>

<p align="center">
  <a href="docs/INDEX.md">研究地图</a> ·
  <a href="docs/KASKAD_MATHEMATICAL_SYSTEM_ARCHITECTURE_V1.md">数学架构</a> ·
  <a href="site/index.html">网页图谱</a> ·
  <a href="docs/VYUNENKO_THEORY.md">V'yunenko 理论</a> ·
  <a href="docs/K3_CANONICAL_SYNTAX.md">K3 语法</a>
</p>

# Kaskad

**从定义到证明边界，每一步数学都可追溯。**

Kaskad 是一个版本化数学研究语料库。它连接定义、公式、公理、猜想、证明、反例和计算证据，同时保留每项主张的前提、依赖关系、来源和状态。

**适合：** 数学家、独立研究者、形式化方法专家和计算科学研究人员。

**研究流程：** 定义 → 论证 → 检查 → 记录

[研究地图](docs/INDEX.md) · [V'yunenko Theory](docs/VYUNENKO_THEORY.md) · [K3 规范](docs/K3_CANONICAL_SYNTAX.md) · [主张登记库](docs/K3_CLAIM_REGISTRY.json) · [开发状态](docs/DEVELOPMENT_STATUS.md)

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

## 核心数学来源

**V'yunenko Theory** 是 Kaskad 的核心数学研究对象。请从[规范理论专著](docs/VYUNENKO_THEORY.md)开始，再查阅[数学系统架构](docs/KASKAD_MATHEMATICAL_SYSTEM_ARCHITECTURE_V1.md)、[学术架构与事实来源图](docs/THEORY_ARCHITECTURE.md)、[规范语法](docs/K3_CANONICAL_SYNTAX.md)和[主张登记库](docs/K3_CLAIM_REGISTRY.json)。

K3 核心、兼容扩展、独立研究计划、应用模型和计算证据属于不同类别。测试或 CI 只能支持特定修订版本上实际执行的检查，不能代替数学证明。

---

## Kaskad 包含什么

- **V'yunenko Theory。** 定义、公式、适用域、经典对应关系和开放问题。
- **K3 规范核心。** 以 1000 为基数的位置系统，具有规范系数、严格语法和精确整数语义。
- **独立研究计划。** 每个方向保留自己的对象、假设和证明义务。思想相似不意味着不同公理系统可以合并。
- **登记库与图结构。** 主张、证明、反例和依赖关系具有标识符及可追踪关系。
- **经典对应文档。** 区分既有对应、特化、新定义和仍未证明的类比。
- **计算证据。** 参考向量、有限检查和可复现实验只支持明确检查过的范围。
- **数学文库。** 编辑版材料链接到规范来源，不创建平行理论版本。

## K3 规范核心

系统基数和合法系数域：

$$
B = 1000,\qquad D_B=\{0,1,\ldots,999\}.
$$

对于有限系数配置 \(a=(a_0,\ldots,a_m)\)：

$$
\text{Val}_{K3}(a)=\sum_{i=0}^{m}a_iB^i,
\qquad a_i\in D_B.
$$

**文字解释：** 配置的数值等于每个系数乘以 1000 的对应位置次幂后求和。

| 符号 | 规范含义 |
|---|---|
| B | 数值基数，等于 1000 |
| k | 相邻分组之间的词法分隔符，不是基数或乘数 |
| S_B | 单独定义的位置移位算子 |
| a_i | 第 i 个位置的系数，范围为 0 到 999 |

例如，50k0k 的配置为 (0, 0, 50)，数值为 50 × 1000² = 50,000,000。k 只用于分隔分组。严格语法和书写模式见 [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)。

## 主张状态：证明不等于测试

Kaskad 不设置“整个理论已证明”或“整个语料库已验证”这样的单一全局状态。状态属于具体主张，并依赖其假设、依赖关系和来源版本。

| 证据类型 | 能说明什么 |
|---|---|
| 定义 / 公理 | 引入对象或起始命题，本身不是定理 |
| 猜想 | 仍开放、需要证明或反例的主张 |
| 定理 / 引理 / 推论 | 具有明确条件和证明的结果 |
| 反例 | 推翻某个精确定义主张的合法对象 |
| 有限穷尽检查 | 覆盖明确指定的整个有限定义域 |
| 计算观察 | 与特定过程、数据集和修订版绑定的结果 |
| 实现状态 | 软件工具的实现状态，不代表数学真理 |

**测试不是证明。CI 只能确认特定 commit 上实际执行的检查。** 只有在完整穷尽有限定义域，且检查谓词与主张完全一致时，有限枚举才能支持该有限域上的结论。

数学、计算、工程和外部科学状态分别记录。仓库中存在材料并不意味着已经通过独立同行评审或获得科学界认可。

## 从哪里开始

| 目标 | 来源 |
|---|---|
| 了解语料库结构 | [研究地图](docs/INDEX.md) · [文档索引](docs/README.md) |
| 学习核心理论 | [V'yunenko Theory](docs/VYUNENKO_THEORY.md) |
| 学习 K3 | [规范语法](docs/K3_CANONICAL_SYNTAX.md) · [数学计算核心](docs/KASKAD_MATHEMATICAL_COMPUTATIONAL_CORE.md) |
| 检查主张 | [主张登记库](docs/K3_CLAIM_REGISTRY.json) · [反例与边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) |
| 学习方法论 | [形式认识论](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [科学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) |
| 检查实现状态 | [开发状态](docs/DEVELOPMENT_STATUS.md) |

[Kaskad 网页图谱](site/index.html)提供可视化导航。规范定义、证明和主张状态仍以源文档和登记库为准。

## 计算可复现性

仓库保留参考向量、schema、测试和 legacy/bootstrap 工具。它们用于复现具体计算检查，但不定义理论，也不能替代证明。现有 reference 测试集可通过以下命令运行：

- [维尤年科 K3 理论——基础规范](docs/VYUNENKO_THEORY.md)
- [瘟疫裁决理论——CV-1](docs/CHUMNY_VERDICT_THEORY.md)
- [级联平衡、规范化与不变量](docs/CHAPTER_II_CASCADE_BALANCE.md)
- [K3 规范语法与形式文法](docs/K3_CANONICAL_SYNTAX.md)
- [K3 规范基础、代数与语义](docs/K3_CANONICAL_FOUNDATIONS_AND_ALGEBRA.md)
- [K3 复合基数算术](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [经典数学与术语对应表](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md)
- [基础数学原理参考手册](docs/MATHEMATICAL_FOUNDATIONS_REFERENCE.md)

该命令只确认实际执行的 reference 测试。它不能证明整个理论、完成迁移或证明 production runtime 已存在。已验证范围记录在 [DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)。新的可执行辅助逻辑不应让 Kaskad 偏离其数学研究定位。

数值结果必须包含代码修订版、参数、数据、方法、硬件和误差范围。不发布未经验证的性能数字。

## 研究诚信与引用

语料库区分作者表述、书面证明、独立审查、计算证据和外部科学评价。不得把猜想升级为定理、把测试升级为证明，或把内部文档描述为外部同行评审。

引用元数据：[CITATION.cff](CITATION.cff) · [BibTeX](CITATION.bib) · [作者与来源政策](docs/ATTRIBUTION_AND_RIGHTS.md)。

截至本次修订，仓库尚未获得 DOI 或 arXiv 标识符。没有可验证来源时，不得声称已正式发表、同行评审或获得外部认可。

## 目录结构与参与

主要目录：docs/ 存放理论、方法论和登记库；schemas/ 存放机器可读契约；tests/ 存放 reference 检查；formal/ 与 research/ 存放形式化材料和独立研究计划；book/ 存放编辑文库；site/ 存放网页图谱。

修改前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。安全策略见 [SECURITY.md](SECURITY.md)。仓库采用 [Apache License 2.0](LICENSE)。

---

Workflow 使用标签为 ubuntu-latest 的 GitHub 托管运行器、
actions/checkout v4 和 actions/setup-node v4。这是对当前 CI 配置的说明，
并非为数值研究实验完全锁定的环境。未来研究计算应记录工具的准确版本、
源代码修订、精度与舍入设置、输入数据及 SHA-256 校验和；随机过程还应
记录 PRNG 和 seed。

## 数据与实验结果

在所检查的仓库树中，没有已发布的数据集、实验测量档案、benchmark 表格
或相应数据校验和。仓库的主要内容是数学理论研究。因此，本 README 不会
编造数据集链接、模型训练结果、运行次数或统计区间。

未来任何计算或经验结果至少应包含：实验标识、理论版本、Git revision、
算法版本、运行环境、输入校验和、参数、精度与舍入模式、PRNG 和 seed、
时间戳、输出工件以及验证状态。原始数据、派生数据和分析结果应分别保存。

## 指标与硬件要求

理论结果的主要评价标准是定义的正确性、假设的完整性、证明的有效性以及
经典数学对应关系的准确性。凡引入物理量或数值量，均应明确其单位。

本版本没有报告硬件测量、模型训练、推理时间、算法性能，也没有与 SOTA
或基线方法进行比较。理论结果不适用硬件性能指标；未来计算实验应随具体
实验协议一并公布硬件信息。

## 集成数学扩展（2026-11-28）

Kaskad 研究文档库现已纳入 K3 有序算术专著、定向位置组合、基数 \(1000=2^3\cdot5^3\) 的双通道几何，以及 K3-M 的十层有限系数轮廓形态学。瘟疫裁决理论 CV-1 1.1.0 还定义了幂等投影 (P_c)，同时保留原始整数求值结果和普通相等关系。

相关应用数学来源分别记录：[DAK](docs/DAK_SYSTEM_MATHEMATICS.md)、[Reaper](docs/REAPER_MATHEMATICAL_FOUNDATIONS.md) 和 [VentuSample 音频数学](docs/VYUNENKO_AUDIO_MATHEMATICS.md)。这些内容是数学模型与对应关系，不表示 Kaskad 实现了这些源项目。

请参阅[CRT 完备化与无限级联](docs/K3_CRT_IDEMPOTENTS_AND_INFINITE_CASCADES.md)、[科学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)、[完整文档目录](docs/INDEX.md)和[语言状态登记册](docs/LANGUAGE_REGISTER.md)。K3 的规范基数、系数范围、分隔符和零位置语义均保持不变。

## 许可证与署名

仓库包含 [Apache License 2.0](LICENSE)。当前目录中没有单独声明数据集
或模型许可证。第三方材料的权利与使用条件必须另行注明。

引用时请使用上方 BibTeX 条目，并记录所用文档版本对应的 commit hash。
在 DOI、SWHID 或归档版本标识实际注册之前，不应填写这些编号。

## 参与贡献与问题报告

报告数学问题时，请提供具体文档与章节、待讨论命题、全部假设，以及最小
反例或可检查的推导过程。报告计算问题时，请提供 Git revision、输入数据
或安全的最小示例、参数、准确环境和实际观察结果。

贡献与审查规则见 [CONTRIBUTING.md](CONTRIBUTING.md)，漏洞报告见 [SECURITY.md](SECURITY.md)。数学建议应明确列出假设并提供可检查的论证；未经独立证明，不得将猜想提升为定理。
