# Kaskad

<p align="center"><strong>K3 位置记数系统的数学研究资料库与精确参考实现。</strong></p>
<p align="center">[English (US)](README.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)</p>

<p align="center"><img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research website preview" width="100%"></p>

[CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml) · [CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml) · [Project Atlas](https://cdn.jsdelivr.net/gh/Ivan-VHS/Kaskad@main/PROJECT_ATLAS.html) · [Machine-readable manifest](project-atlas/atlas.json)

## 研究概览

Kaskad 将数学研究组织为可追溯的定义、假设、主张、证明义务、反例、可复现的计算证据以及面向读者的出版内容。Python 包是有限 K3 运算的精确参考实现。原生 C 工具和静态研究网站是独立的实现与展示层。

## 仓库结构

- 基础层：规范术语、假设、定义和符号约定。
- K3 系统：以 1000 为基数的位置记数法、规范语法和有限运算。
- 主张与证明：主张注册表、证明义务、推导过程和审查状态。
- 反例：已知边界、失败案例和开放问题。
- 计算证据：可复现的有限实验和实现追踪记录。
- 出版物与网站：由主要研究记录整理而成的读者材料。

### 网站不是规范研究记录。

静态网站用于导航和展示。定义、假设、证明义务、反例和可复现过程仍保存在源仓库及规范文档中。

## K3 位置记数系统

K3 的基数为 B = 1000 = 10³。有限数值由位置组表示，每组的规范系数范围为 0 至 999；每个系数乘以对应的 1000 次幂。分隔符 `k` 用于分隔位置组，不是乘法运算符。规范表示所需的零必须保留。Python 参考包实现了有限 K3 数值的解析、格式化、规范化、精确整数运算、比较和序列化。K3-TI 有限测度 API 使用精确有理数运算；连续积分和浮点近似不属于该精确 API。

## 推荐研究流程

先阅读研究索引，并找到正在讨论的术语或主张对应的规范记录。在引用结论前，先阅读其假设和依赖关系。检查推导时，应将逻辑论证与支持性计算分开。按照文档记录的输入和过程复现实验，并准确说明实验能够证明什么。发布解释性文章时，应链接回主要定义、主张记录和证据。

## 安装精确 Python 参考实现

要求：Python 3.11 或更新版本。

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

## 运行研究网站

要求：Python 3 和现代浏览器。

~~~sh
python -m http.server 8080 --directory site
~~~

在浏览器中打开 http://127.0.0.1:8080。

## 构建原生工具

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

Python 参考包与原生工具是独立实现。原生构建成功并不能证明某个数学主张为真。

## 如何理解证据

每个研究陈述都应标记正确的认识论状态。定义明确术语；假设说明论证前提；定理必须在其假设下具有有效推导；猜想在得到证明或反例之前保持开放；独立审查记录对某一具体论证的评估；有限计算只报告实际计算范围内的结果。不要在 README、出版物、图示或软件输出中混淆这些类别。

证据模型刻意保持谨慎：计算可以验证有限案例、发现反例或帮助定位实现缺陷，但不能替代对一般性命题的证明。

## 学术诚信与贡献

保留主要来源的可追溯性、引用、署名和第三方声明。修改定义或主张时，应同步更新规范记录及依赖它的出版内容。增加计算功能时，应记录输入范围、算法、精确性保证和限制。将可复现测试数据与解释性文字分开。不得未经证明就把假设提升为定理，也不得将软件测试通过视为数学证明。

Kaskad 是研究与软件仓库，并不宣称其中每个陈述都已得到独立证明。使用某项结果前，请阅读规范记录、明确假设和审查状态。

## 研究导航

[研究索引](docs/INDEX.md) · [V'yunenko 理论](docs/VYUNENKO_THEORY.md) · [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md) · [主张注册表](docs/K3_CLAIM_REGISTRY.json) · [形式认识论与证明框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [反例与边界](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) · [实现可追溯性](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md) · [科学数学文档标准](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) · [书籍索引](book/README.md)

See [CONTRIBUTING.md](CONTRIBUTING.md) and [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) before changing primary research material. Kaskad is distributed under [Apache-2.0](LICENSE).

---

<p align="center"><sub>Kaskad · K3 positional system · Mathematical research · Four-language documentation</sub></p>
