# Kaskad：Vyunenko K3 理论研究资料库

> 数学研究仓库与精确参考实现，研究以 1000 为基数的有限级联数、相关代数运算和计算模型。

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

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [LICENSE](LICENSE)。请始终区分原创研究、已确立的数学结果、引用资料和计算演示。
