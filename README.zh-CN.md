![Kaskad — 数学研究资料库](assets/kaskad-jade-brand.svg)

# Kaskad

**让数学可以追溯——从第一个定义到证明的边界。**

Kaskad 是一个面向数学家、独立研究人员、形式化方法专家和科学编辑的版本化数学研究资料库。定义、公理、假设、定理、证明、反例和计算证据通过可追溯的依赖关系相互连接，同时明确保留每项主张的前提条件与认识论状态。

**核心价值：** 读者不仅能了解提出了什么主张，还能看到其成立条件、证据来源与适用边界。

**标志性研究流程：** `主张 → 证据 → 边界 → 复审`

- 将每项主张追溯到定义、假设、依赖关系和来源版本。
- 区分数学证明、猜想、有限验证、计算观察和数值估计。
- 将反例和未完成的证明义务保留为正式研究成果的一部分。

[研究导航](docs/INDEX.md) · [主张登记册](docs/K3_CLAIM_REGISTRY.json) · [品牌与科学传播](docs/BRAND_POSITIONING_V1.md)

**标志性流程：** `命题 → 证据 → 边界`

---

[研究导航](docs/INDEX.md) · [命题登记册](docs/K3_CLAIM_REGISTRY.json) · [经典数学对应关系](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md)

[English](README.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

## 一分钟了解 K3

普通十进制写法中的 50,000,007，在 K3 中可以按每组三位数字写成：

**50k0k7**

这里的 **k** 是组与组之间的分隔符。它不表示乘法，也不是数字。

| 写法 | 从高位到低位的分组 | 数值 |
|---|---:|---:|
| **7** | (7) | 7 |
| **1k** | (1, 0) | 1,000 |
| **50k0k7** | (50, 0, 7) | 50,000,007 |
| **50k7** | (50, 7) | 50,007 |
| **50k0k** | (50, 0, 0) | 50,000,000 |

**50k0k7** 中间的零占据一个独立的位置。删除它就会改变数值：**50k7 = 50,007**。因此，不能在没有明确规则和相应证明的情况下删除或移动零与分隔符。

## 三个关键定义

**1. 基数。** K3 固定使用基数

旧版参考实现、历史测试和参考向量用于支持对具体运算的有限检查。旧版 Python 测试命令不会作为受支持流程提供。Reaper/Pytyliki 原生验证路径仍属于未完成的迁移工作；在语义、证据和 CI 等价性得到证明之前，不声明已有原生测试命令。

Windows PowerShell：

~~~powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
~~~

测试检查具体的解析与格式化案例、系数求值、规范化、算术、除法、整除性、序列化和参考向量。它们不会证明一般性定理，也不会验证所有数学扩展。

请在 [GitHub Actions](https://github.com/Ivan-VHS/Kaskad/actions) 中检查具体 commit 的 CI。准备本版 README 时，源 main 修订 **eac38c147001ea554b3afdad2e659000ef1404e6** 没有 GitHub status-check 记录。因此，本 README 不声称当前 main 已通过 CI。

## 项目范围与原生实现

Kaskad 是数学研究仓库，不是操作系统、编程语言、IDE、应用程序或通用软件产品。DAK、Reaper、Pytyliki、OPlague 和 VentuSample 相关内容仅表示明确限定的数学对应关系，不表示共享代码或产品集成。

Kaskad 自有实现逻辑仅允许使用 **Reaper** 与 **Pytyliki**。Reaper 负责规范数学语义；Pytyliki 支持原生验证与系统工具。Python、JavaScript 和 TypeScript 不得用于 Kaskad 自有源代码、测试、生成器、验证器、构建逻辑或必需工具。

**迁移尚未完成。** 已记录的基线清单包含 27 个旧语言源文件（12 个 Python、15 个 JavaScript）及其 runtime/CI 依赖配置。在语义与证据等价、独立验证、CI 迁移以及干净 checkout 的可复现性得到证明之前，不得声称这些文件已迁移或删除。

参见[项目契约](project-contract.json)、[数学质量契约](quality-mathematics.json)、[计算质量契约](quality-computation.json)、[原生语言政策](docs/NATIVE_LANGUAGE_POLICY.md)、[开发状态](docs/DEVELOPMENT_STATUS.md)和[仓库架构](docs/REPOSITORY_ARCHITECTURE.md)。

## 当前证据快照

K3 登记库包含 **113 项主张**，依赖图包含 **113 个节点和 140 条有向边**。这些数字不代表已证明定理的数量。当前登记库尚未记录对证明主张的独立数学审查。

截至 2026 年 12 月 2 日，最近观察到的 **main** 修订为 **5f0c515cfd611eceec9f3250076e3605430894c9**。GitHub 对该 commit 未返回 combined status checks，因此该修订的 CI **尚未验证**。空状态列表既不表示通过，也不表示失败。

## Kaskad 的原则

- **Kaskad 文档库和维尤年科 K3 理论的作者：** [Ivan-VHS](https://github.com/Ivan-VHS)。角色、材料来源和作者权利范围见 [AUTHORS.md](AUTHORS.md) 与[署名说明](docs/ATTRIBUTION_AND_RIGHTS.md)。
- **引用方式：** [CITATION.cff](CITATION.cff) 和 [CITATION.bib](CITATION.bib)。目前尚未分配 DOI 或 arXiv 标识符。
- **许可证：** 仓库根目录声明 Apache-2.0。没有单独声明仅适用于 README 文本的许可证；第三方材料保留各自的许可条款。
- **提交修改建议：** [CONTRIBUTING.md](CONTRIBUTING.md) 或 [GitHub Issues](https://github.com/Ivan-VHS/Kaskad/issues)。
- **已确认错误的记录：** [ERRATA](docs/ERRATA.md)。

贡献前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。作者权利、引用与第三方材料由[署名政策](docs/ATTRIBUTION_AND_RIGHTS.md)约束。知识体系采用 [Apache-2.0 License](LICENSE)。

