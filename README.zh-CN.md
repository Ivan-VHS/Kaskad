# Kaskad：Vyunenko K3 理论研究资料库

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** 作品集采用统一的视觉外壳；每个产品自身的用途、技术边界、成熟度与身份仍是首要准则。

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** 本项目采用统一的作品集视觉外壳，同时保留 Kaskad 的研究身份、数学记号与科学数据语义。[作品集品牌规范](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md)。

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** 本项目采用统一的作品集视觉外壳，同时保留 Kaskad 的研究身份、数学记号与科学数据语义。[作品集品牌规范](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md)。

**围绕 K3 位置数制的数学研究仓库，包含形式化、计算和说明性记录。**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · **简体中文**

## 研究主题

Kaskad 致力于发展并记录 Vyunenko K3 理论。其基础位置对象是以如下基数表示的有限整数系数序列：

\[
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
\]

符号 'k' 用于分隔相邻的千进制位置组，是组分隔符，不是乘号。

## 仓库内容

- 包含定义、假设、主张和证明义务的形式化研究资料。
- 精确有限算术与 Python 参考实现。
- 代数、数论、组合、概率和拓扑扩展。
- 原生 C11/C++ 组件与研究工作台工具。
- 可复现计算实验、测试、示例和引用元数据。

## 证据与数学状态

仓库明确区分定义、猜想、拟议命题、证明、经评审结果和计算证据。测试通过或有限计算结果只能支持已验证范围，本身并不能证明不受限制的一般数学定理。研究主张应结合其明确假设和证明材料进行评估。

## 快速开始

需要 Python 3.11 或更高版本。

~~~bash
python -m pip install -e ".[test]"
python -m pytest
~~~

## 原生组件

仓库还包含基于 CMake 的原生组件。需要 CMake 3.16 或更高版本，以及适用于已配置目标的 C/C++ 工具链。

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

## 文档与引用

- [Vyunenko K3 理论](docs/VYUNENKO_THEORY.md)
- [文档索引](docs/README.md)
- [引用元数据](CITATION.cff) 和 [BibTeX](CITATION.bib)
- [作者与来源说明](AUTHORS.md)

## 参与和许可证

软件测试通过不等于数学证明。证明草稿不会仅因存在文本而自动成为独立评审结果。引用命题前应阅读规范记录及其前提。

## 导航与许可证

- [Research index](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [Formal proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)

修改研究材料时请保留作者归属、来源引用和第三方 notices。请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md)。许可证：[Apache-2.0](LICENSE)。

## 新手资源

- [入门指南](GETTING_STARTED.zh-CN.md)
- [常见问题](FAQ.zh-CN.md)

## 仓库工程完整性
项目 0→100 验收地图见[工程完整性配置](docs/REPOSITORY_ENGINEERING_COMPLETENESS_V1.md)。路径与工作流机器契约见[repository-completeness.v1.json](repository-completeness.v1.json)。运行 `python tools/verify_repository_completeness.py` 进行检查。
