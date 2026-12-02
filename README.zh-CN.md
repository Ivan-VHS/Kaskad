![Ivan-VHS / Kaskad](assets/ivan-vhs-brand.svg)

# Kaskad

**让每一项数学假设都清晰可见。**

Kaskad 是一个结构化数学研究资料库，面向数学家、形式化方法研究人员以及需要追踪“想法如何成为精确定理或命题”的技术读者。定义、公理、假设、证明、反例、计算观察和来源引用彼此关联，但不会被混为同一种确定性结论。

**适用场景：** 必须明确区分已证明定理、猜想、有限计算、数值估计和尚未完成的证明义务的研究工作。

**标志性流程：** `命题 → 证据 → 边界`

- 将每项命题关联到其假设、定义域、依赖关系、版本和认识论状态。
- 严格区分数学证明、有限验证、计算观察与数值近似。
- 除非存在明确的数学映射，否则保持独立研究计划及其公理体系彼此分离。

[研究导航](docs/INDEX.md) · [命题登记册](docs/K3_CLAIM_REGISTRY.json) · [经典数学对应关系](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md)

[English](README.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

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

## 仓库功能的数学模型

KASKAD-RFM 通过二十个功能坐标描述 Kaskad，包括类型化能力、依赖关系、资源约束、实现状态和多维完整性向量。目前所有坐标均为 PARTIAL；参数配置为 UNASSESSED。这并不代表未经验证的功能已经实现。

[数学规范](docs/REPOSITORY_FUNCTIONAL_MATHEMATICS.md) · [机器可读模型](docs/REPOSITORY_FUNCTIONAL_MODEL.v1.json) · [JSON Schema](schemas/kaskad-repository-functional-model.v1.schema.json)

## 开始研究

从[数学资料地图](docs/INDEX.md)开始，随后探索 [V'yunenko Theory](docs/VYUNENKO_THEORY.md)、[K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)、[主张登记库](docs/K3_CLAIM_REGISTRY.json)以及[反例与适用边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)。

独立研究方向请参阅 [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md)。与经典成果的比较见[经典数学对照表](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md)。研究流程与整体架构汇总于[文档索引](docs/README.md)。

## 计算可复现性

当前 `src/kaskad_k3/` 包及 Python 测试作为 legacy/bootstrap 兼容材料保留，用于逐步迁移。根据仓库约定，新的可执行辅助逻辑只能由 Reaper 或 Pytyliki 实现；不得新增 Python/JavaScript 验证器、生成器、测试、构建逻辑或运行时依赖。只有当 Reaper/Pytyliki 替代实现证明输出等价，并保留 ID、链接、依赖关系和 provenance 后，才可停用旧工具。下面的命令只运行现有兼容性测试，不代表迁移完成、生产级语义一致或数学证明。

在项目根目录运行这组 legacy 兼容性测试：

~~~bash
PYTHONPATH=src python -m unittest discover -s tests -v
~~~

计算检查只支持实际测试过的案例与范围。它们补充数学证明，但不能取代数学证明。

## 研究与编辑文库

Kaskad 汇集登记库、依赖图、数据模式、研究材料和图书出版层。规范数学内容保留在首要来源文档中；索引与编辑版本指向这些来源，而不会另行制造相互竞争的表述。

- [完整资料索引](docs/INDEX.md)
- [K3 科学整合](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [形式认识论与证明框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [知识体系互相强化计划](docs/KASKAD_RECIPROCAL_STRENGTHENING_PROGRAM.md)
- [数学文库](book/README.md)
- [作者权利与署名](docs/ATTRIBUTION_AND_RIGHTS.md)

## Kaskad 的原则

基础精确。研究连贯。证明诚实。计算可复现。

贡献前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。作者权利、引用与第三方材料由[署名政策](docs/ATTRIBUTION_AND_RIGHTS.md)约束。知识体系采用 [Apache-2.0 License](LICENSE)。

