# Kaskad — Vyunenko Theory K3 数学研究资料库

> 研究有限 base-1000 级联数、相关算术运算及计算模型的数学研究仓库与参考实现。

[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · **简体中文**

Kaskad 将 Vyunenko Theory K3 研究计划整理为结构化资料库，包含定义、形式化命题、证明义务、参考代码和可复现实验。该仓库面向希望同时检查数学模型与精确计算行为的研究者和开发者。

## 研究主题

基础位置对象是一个以 1000 为基数的有限整数系数序列：

```math
B = 1000 = 10^3,  N = \sum_{i=0}^{m} a_i B^i
```

符号 `k` 用于分隔相邻的千进制位置组。它是分组分隔符，不是乘号。

## 仓库内容

- 包含定义、假设、命题和证明义务的结构化研究资料库。
- 精确有限算术与 Python 参考实现。
- 代数、数论、组合、概率和拓扑方向的扩展研究。
- 原生 C11/C++ 组件与研究工作台工具。
- 可复现计算实验、测试、示例和引用元数据。

## 证据与数学状态

Kaskad 明确区分定义、猜想、拟议命题、证明、经审查的结果和计算证据。测试通过或有限计算只支持已验证的范围，本身不能证明无条件的一般定理。每项研究主张都应结合其假设和证明材料进行评估。

## 快速开始

需要 Python 3.11 或更新版本。

```bash
python -m pip install -e ".[test]"
python -m pytest
```

仓库还包含基于 CMake 的原生组件。构建已配置的原生目标需要 CMake 3.16+ 和兼容的 C/C++ 工具链：

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## 研究文档与引用

- [Vyunenko Theory K3](docs/VYUNENKO_THEORY.md)
- [Minkowski Factory 应用模型](docs/07-applied-models/MINKOWSKI_FACTORY_MODEL_V1.md)
- [文档索引](docs/README.md)
- [引用元数据](CITATION.cff) · [BibTeX](CITATION.bib)
- [作者与来源记录](AUTHORS.md)

## 贡献与许可证

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [LICENSE](LICENSE)。请保持原创研究、已确立的数学结果、引用材料和计算示例之间的区别。

## 搜索关键词

Vyunenko Theory K3 · base-1000 数制 · 有限级联数 · 精确算术 · 位置记数系统 · 数学研究资料库 · Python 参考实现 · C11 计算数学
