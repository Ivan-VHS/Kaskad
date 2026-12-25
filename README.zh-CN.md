# Kaskad

<!-- README_LANGUAGE_SWITCHER -->
**语言：** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->
> 项目总览：[Ivan-VHS 项目组合索引](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_INDEX.md).

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** 本项目采用统一的作品集视觉外壳，同时保留 Kaskad 的研究身份、数学记号与科学数据语义。[作品集品牌规范](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md)。

**围绕 K3 位置数制的数学研究仓库，包含形式化、计算和说明性记录。**

Kaskad 将定义、命题、证明义务、计算实验和出版材料组织在可追溯的仓库中。Python 包是有限 K3 运算的精确参考实现；Native C 工具和静态研究网站属于独立实现层。

[![CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml)

## 研究结构

| 层 | 内容 |
|---|---|
| 基础 | 规范术语、假设和定义 |
| K3 系统 | Base-1000 位置记数法、语法和有限运算 |
| 命题与证明 | 命题登记、证明义务、推导和评审状态 |
| 反例 | 已知边界、失败案例和开放问题 |
| 计算证据 | 可重复的有限实验和实现追踪 |
| 出版物 | 根据原始记录整理的读者材料 |
| Research website | 静态导航与展示层 |

网站不是数学真理的来源。规范定义、假设、证明记录和计算程序仍以仓库中的记录为准。

## K3 位置数制

K3 的基数为 B = 1000 = 10^3。有限 K3 数值由位置组表示，每组规范系数为 0 到 999。每个系数乘以对应的 1000 次幂。分隔符 k 用于分隔位置组，不是乘法运算符。规范表示所需的零必须保留。

Python reference package 实现有限 K3 值的解析、格式化、规范化、精确整数运算、比较和序列化。K3-TI 有限测度 API 使用精确有理数运算。连续积分与浮点近似不属于该精确 API。

## 安装 Python reference package

需要 Python 3.11+。

~~~sh
python -m pip install -e .
~~~

~~~python
from kaskad_k3 import add, parse_k3, format_k3

total = add("1k", "1")
value = parse_k3("1k1")

assert total == "1k1"
assert value == 1001
assert format_k3(value) == "1k1"
~~~

## 启动研究网站

需要 Python 3 和现代浏览器。

~~~sh
python -m http.server 8080 --directory site
~~~

打开 [http://127.0.0.1:8080](http://127.0.0.1:8080)。静态网站只是展示层；其中图表和摘要不是数学证明。

## 构建 Native 工具

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

Python reference package 与 Native 工具是独立实现。构建成功并不能证明数学命题为真。

## 正确理解证据

| 记录类型 | 含义 |
|---|---|
| Definition | 数学对象或术语的含义 |
| Assumption / postulate | 论证中使用的前提 |
| Theorem with proof | 在明确前提下的推导 |
| Hypothesis / conjecture | 仍需证明或反例的开放命题 |
| Independent review | 对某一论证或命题的评估 |
| Finite computation | 仅对实际输入和执行程序有效的证据 |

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
