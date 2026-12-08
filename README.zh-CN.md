# Kaskad

<p align="center"><img src="assets/ivan-vhs-brand.svg" alt="Ivan=VHS — Kaskad" width="100%"></p>

**假设明确、主张可追溯、证明边界诚实的数学研究体系。**

Kaskad 是一个版本化数学研究语料库。它通过稳定标识符与显式依赖关系，将定义、公理、猜想、定理、证明、反例和计算证据连接起来。

核心研究路线是[维尤年科理论](docs/VYUNENKO_THEORY.md)及其 K3 位置核心。独立研究计划保留各自的对象、假设和适用边界；共享文档结构不会把它们合并为同一套公理体系。

[维尤年科理论](docs/VYUNENKO_THEORY.md) · [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md) · [主张注册表](docs/K3_CLAIM_REGISTRY.json) · [研究索引](docs/INDEX.md) · [科学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) · [文档索引](docs/README.md)

![Kaskad 数学研究图谱 — 导航图示，并非应用界面截图](assets/kaskad-jade-atlas.svg)

## 一分钟了解 K3

**基数：** `B = 1000 = 10³`。

**规范系数：** `D_B = {0, 1, …, 999}`。

**有限级联的位置值：**

`Val_K3(a_m, …, a_0) = Σ_{i=0}^{m} a_i × 1000^i`

*朗读：* 级联的值等于各个系数分别乘以一千的对应位置次幂后再求和。

符号 `k` 用于分隔相邻分组，并推进到基数的下一个幂次。它是位置分隔符，不是乘号。零位置具有结构意义，不能随意删除或重排。准确的书写、导入和规范化规则见 [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)。

K3 的算术值与通常的整数算术一致。研究对象在于位置组织、规范表示以及围绕级联构建的结构。不能仅凭术语推断新颖性；每个新构造都需要精确定义、与既有数学的比较以及证明。

## 严谨性是数据模型的一部分

每项数学主张都应明确给出：

- 对象、类型、定义域和单位；
- 假设及其依赖关系；
- 认识论状态和证据类型；
- 证明，或者明确说明缺少证明；
- 反例、限制及尚未完成的义务；
- 来源、版本和更正历史。

语料库区分定义或公设、带证明的定理、猜想或开放问题、独立审查、有限计算测试和实验观察。测试通过不等于数学证明；论文中写有证明也不代表独立审查已经完成。单项主张的状态以注册表和主要来源文档为准。

## 研究结构

- **维尤年科理论与 K3：** 位置基础、语法、算术、结构性质和形式扩展。
- **主张注册表与依赖图：** 稳定标识符、类型化关系、状态和来源追溯。
- **证明与反例：** 命题、适用条件、边界及审查义务。
- **独立研究计划：** 高斯海等研究方向保持独立基础，除非建立严格的数学映射。
- **应用模型：** 将数学结构用于具体领域，但不取代证明或工程验证。
- **计算证据：** 参考向量、可复现输入和验证实现只支持其实际覆盖的情况。
- **数学图书馆：** 面向读者的编辑版本从主要来源派生，不另立竞争性理论文本。

从[研究资料地图](docs/INDEX.md)开始，然后阅读[维尤年科理论](docs/VYUNENKO_THEORY.md)、[K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)、[主张注册表](docs/K3_CLAIM_REGISTRY.json)以及[反例与适用边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)。

## 计算政策与可复现性

Kaskad 是数学研究语料库，不是操作系统、通用编程语言或独立 IDE。可执行工具仅作为辅助设施，用于精确计算、有限检查和可复现实验；它们不会改变数学主张的认识论状态。

Kaskad 新增的自有可执行逻辑仅允许使用 **Reaper 与 Pytyliki**：Reaper 负责规范数学语义，Pytyliki 提供原生验证和系统支持。不得新增 Python、JavaScript 或 TypeScript 实现逻辑。当前仓库仍保留 legacy 文件及其 runtime/CI 配置；迁移尚未完成。只有在语义和证据 parity、CI 迁移及干净 checkout 可复现性均得到验证后，才能移除旧实现。参见[原生语言政策](docs/NATIVE_LANGUAGE_POLICY.md)。

## 文档导航

| 领域 | 规范入口 |
|---|---|
| 研究计划与数学导航 | [研究索引](docs/INDEX.md) |
| K3 数学来源 | [维尤年科理论](docs/VYUNENKO_THEORY.md) |
| 语法与规范表示 | [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md) |
| 机器可读的主张状态 | [主张注册表](docs/K3_CLAIM_REGISTRY.json) |
| 科学文档要求 | [科学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) |
| 证明与认识论方法 | [形式认识论框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) |
| 公式到实现的追溯 | [实现追溯索引](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md) |
| 原生实现政策 | [Reaper/Pytyliki 政策](docs/NATIVE_LANGUAGE_POLICY.md) |
| 编辑出版物 | [Kaskad 数学图书馆](book/README.md) |
| 作者权利与署名 | [署名政策](docs/ATTRIBUTION_AND_RIGHTS.md) |

提交更改前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)、[科学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)及[署名政策](docs/ATTRIBUTION_AND_RIGHTS.md)。数学更正必须可追溯；已接受的 ADR 不得被悄悄改写。

Kaskad 采用 [Apache-2.0 License](LICENSE)。请保留作者身份、参考文献和第三方声明。

**基础精确。证明诚实。计算可复现。**
