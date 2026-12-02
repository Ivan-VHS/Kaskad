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

请引用具体 Git 修订版。引用元数据见 [CITATION.cff](CITATION.cff) 和 [CITATION.bib](CITATION.bib)。许可证：[Apache-2.0](LICENSE)。

## CV-P 与数学知识转换

[CV-P](docs/CHUMNY_VERDICT_THEORY.md) 保留普通数值计算，并在表达式求值完成后单独记录判定投影。[数学知识转换模型](docs/MATHEMATICAL_KNOWLEDGE_TRANSITION_MODEL.md) 跟踪主张、证据、修订和研究状态变化。两项扩展均不改变 K3 的位置算术。
