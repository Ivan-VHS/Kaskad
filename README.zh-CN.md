# Kaskad

**让数学可追溯：从最初的定义，到证明能够抵达的边界。**

Kaskad 是一个数学研究环境，将理论、定义、猜想、证明、反例与计算证据组织为相互关联、可供检查的知识体系。它不只是公式展示页，而是一套数学知识架构：每个对象都有上下文，每项主张都有前提与状态，每条依赖关系都有可追溯的依据。

知识体系以 V'yunenko Theory 与 K3 系统为核心，同时容纳独立数学研究方向、形式化研究工具、主张登记库和编辑出版体系。

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

## 从思想走向数学结构

- **理论核心。** K3 的规范定义、公式、公理基础与结构构造被组织为相互关联的数学系统。
- **V'yunenko Theory。** 中央研究体系汇集公式、适用范围、经典对应关系与开放问题。
- **独立研究方向。** Gauss Sea 建立关于事件空间、记忆、拓扑与动力学的独立公理体系，不与 K3 混为一体。
- **主张登记库。** 定义、已撰写的证明、开放猜想、反例和应用模型拥有明确区分的状态。
- **验证架构。** 对象、类型、维度、定义域、依赖、前提和反例都被视为数学主张的一部分，而不是公式之后的脚注。
- **经典数学对照。** 专门的 crosswalk 资料指出某个构造何时对应已知数学、何时属于特殊化、何时引入了新定义。
- **计算证据。** 参考向量、测试、有限范围检查和辅助实现帮助复现具体运算。
- **数学文库。** 编辑出版层将规范来源整理成卷册，同时避免产生与原理论相竞争的版本。

## 严谨性是设计的一部分

Kaskad 区分数学证明、已撰写的证明文本、独立审查、有限计算实验和软件测试。测试通过不等于定理成立；开放猜想不会被伪装成结果；反例不会为了让叙事更漂亮而被删除。状态始终对应具体主张及其前提。

这种纪律让知识体系不仅服务于理论作者，也适合希望准确理解主张内容及其依据的数学家、开发者、教师和研究人员。

## 开始研究

从[数学资料地图](docs/INDEX.md)开始，随后探索 [V'yunenko Theory](docs/VYUNENKO_THEORY.md)、[K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)、[主张登记库](docs/K3_CLAIM_REGISTRY.json)以及[反例与适用边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)。

独立研究方向请参阅 [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md)。与经典成果的比较见[经典数学对照表](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md)。研究流程与整体架构汇总于[文档索引](docs/README.md)。

## 计算可复现性

旧版参考实现、历史测试和参考向量用于支持对具体运算的有限检查。旧版 Python 测试命令不会作为受支持流程提供。Reaper/Pytyliki 原生验证路径仍属于未完成的迁移工作；在语义、证据和 CI 等价性得到证明之前，不声明已有原生测试命令。

计算检查只支持实际测试过的案例与范围。它们补充数学证明，但不能取代数学证明。

## 研究与编辑文库

Kaskad 汇集登记库、依赖图、数据模式、研究材料和图书出版层。规范数学内容保留在首要来源文档中；索引与编辑版本指向这些来源，而不会另行制造相互竞争的表述。

- [完整资料索引](docs/INDEX.md)
- [K3 科学整合](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [形式认识论与证明框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [知识体系互相强化计划](docs/KASKAD_RECIPROCAL_STRENGTHENING_PROGRAM.md)
- [数学文库](book/README.md)
- [作者权利与署名](docs/ATTRIBUTION_AND_RIGHTS.md)

## 项目范围与原生实现

Kaskad 是数学研究仓库，不是操作系统、编程语言、IDE、应用程序或通用软件产品。DAK、Reaper、Pytyliki、OPlague 和 VentuSample 相关内容仅表示明确限定的数学对应关系，不表示共享代码或产品集成。

Kaskad 自有实现逻辑仅允许使用 **Reaper** 与 **Pytyliki**。Reaper 负责规范数学语义；Pytyliki 支持原生验证与系统工具。Python、JavaScript 和 TypeScript 不得用于 Kaskad 自有源代码、测试、生成器、验证器、构建逻辑或必需工具。

**迁移尚未完成。** 已记录的基线清单包含 27 个旧语言源文件（12 个 Python、15 个 JavaScript）及其 runtime/CI 依赖配置。在语义与证据等价、独立验证、CI 迁移以及干净 checkout 的可复现性得到证明之前，不得声称这些文件已迁移或删除。

参见[项目契约](project-contract.json)、[数学质量契约](quality-mathematics.json)、[计算质量契约](quality-computation.json)、[原生语言政策](docs/NATIVE_LANGUAGE_POLICY.md)、[开发状态](docs/DEVELOPMENT_STATUS.md)和[仓库架构](docs/REPOSITORY_ARCHITECTURE.md)。

## 当前证据快照

K3 登记库包含 **113 项主张**，依赖图包含 **113 个节点和 140 条有向边**。这些数字不代表已证明定理的数量。当前登记库尚未记录对证明主张的独立数学审查。

截至 2026 年 12 月 2 日，最近观察到的 **main** 修订为 **5f0c515cfd611eceec9f3250076e3605430894c9**。GitHub 对该 commit 未返回 combined status checks，因此该修订的 CI **尚未验证**。空状态列表既不表示通过，也不表示失败。

## Kaskad 的原则

基础精确。研究连贯。证明诚实。计算可复现。

贡献前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。作者权利、引用与第三方材料由[署名政策](docs/ATTRIBUTION_AND_RIGHTS.md)约束。知识体系采用 [Apache-2.0 License](LICENSE)。
