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

## 安装 Kaskad Workbench

使用仓库中的安装器安装 Workbench 或独立组件：

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kaskad-workbench --target ~/Applications/Kaskad
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kaskad
```

用户安装根目录为 `~/Applications/Kaskad`，Workbench 位于 `kaskad-workbench/`。其他软件包 ID 以安装器目录为准。参见[安装器指南](.ivhs-package-manager/README.md)和[软件包目录](.ivhs-package-manager/catalog.json)。

## 研究网站与原生工具

启动静态研究网站：

```sh
python -m http.server 8080 --directory site
```

打开 [http://127.0.0.1:8080](http://127.0.0.1:8080)。网站只是展示层；规范定义、命题、研究文档和计算证据仍以仓库内容为准。

![Kaskad 当前研究网站截图](assets/screenshots/kaskad-live-site.png)

仓库根目录的 CMake 工程提供原生研究搜索和函数访问工具：

```sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

Python K3 参考包与 native utilities 是两个独立实现面。原生工具构建通过并不代表数学证明已经成立。

## 证据类型与解释方式

| 记录 | 能够说明什么 |
|---|---|
| 定义 | 数学对象或术语的含义 |
| 公设 / 假设 | 论证明确采用的前提 |
| 带证明的定理 | 在给定假设下推导出的结论 |
| 假说 / 猜想 | 仍需证明或反例的开放命题 |
| 独立审查 | 对某一具体论证或命题的评价 |
| 有限计算测试 | 实际执行的输入和过程所覆盖的行为 |

软件测试通过不是数学证明；证明草稿也不自动等于独立审查。有限计算只能支持或挑战其实际输入和程序覆盖的命题。请查看每个命题的规范记录，不要根据摘要或示意图推断其状态。

## 研究资料与治理

- [完整研究索引](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md)
- [K3 复合进制算术](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [科学整合文档](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [K3 命题注册表](docs/K3_CLAIM_REGISTRY.json)
- [K3 参考向量](docs/K3_REFERENCE_VECTORS.json)
- [形式化认知与证明框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [反例与适用边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [实现可追溯性](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [书籍与发行](book/README.md)

## 视觉系统、贡献与项目状态

项目遵循 [IVHS Triad 22 色彩系统](design-system/IVHS_COLOR_SYSTEM_V1.md)。使用 `python design-system/validate_palette.py` 校验规范色彩 token。

- [开始使用](GETTING_STARTED.md)：构建、运行和验证第一条受支持流程。
- [常见问题](FAQ.md)：项目边界和常见问题。
- [项目功能审计](PRODUCT_CORE_AUDIT_V1.json)：记录选定模块、观察到的实现状态、源码路径和产品化门槛。

审计清单是可追踪的选择与集成契约；其中状态标签不代表功能已通过运行时或发布验证。阅读 [贡献说明](CONTRIBUTING.md) 并遵守 [Apache-2.0 许可证](LICENSE)。
