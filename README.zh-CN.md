<!-- Kaskad README · 简体中文 · top-tier repository identity v1 -->
<!-- Kaskad / editorial README identity 2027 -->
<div align="center">
<img src="docs/brand/readme-cover-2027.svg" alt="Kaskad editorial identity cover" width="100%" />
<h1>Kaskad — Vyunenko Theory K3 研究资料库</h1>
<p><strong>有限的千进制级联算术、形式化命题与可复现计算模型。</strong></p>
<p><a href="README.md">English</a> · <a href="README.uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>
</div>

## 项目概览

Kaskad 将 Vyunenko Theory K3 研究计划组织为定义、形式化命题、证明义务、参考实现和可复现实验。统一级联理论（KASKAD-UCT）通过明确且附带证据的桥接关系连接独立定义的数学理论，而不强迫不同领域合并为人为的单一公理系统。

## 研究能力

- 基础：有限的 1000 进制级联数及其算术。
- 形式结构：定义、假设、定理、证明义务与开放问题。
- 计算证据：参考代码、精确有限测试和可复现实验。
- 理论桥接：不同数学领域之间的类型化链接。
- 研究资料库：版本化手稿、登记表和机器可读元数据。

## 数学对象

```text
N = Σ(aᵢ × 1000ⁱ)

符号 k 用于分隔相邻的千位位置组；它是组分隔符，不是乘号。
```

## 研究流程

提出定义 → 声明假设 → 记录命题 → 明确证明义务 → 测试有限情况 → 发布证据与当前状态。

## 快速开始

运行 `.rpr` 研究模块需要 Reaper CLI/runtime。CMake 3.16+ 和兼容的原生编译器为可选项，仅供原生计算提供程序使用。

```bash
reaper src/reaper/k3_radix_arithmetic.rpr
reaper src/reaper/k3_radix_arithmetic_tests.rpr
```

## 证据规范

定义、形式化证明、有限计算测试和经验数据属于不同类型的支持。有限测试通过并不能证明一般定理。每项命题都必须关联当前证明状态和未完成的证明义务。

## 架构职责

Reaper `.rpr` 负责研究工作流、验证与可复现执行。数学定义、证明记录和源手稿仍是规范研究内容；原生提供程序仅用于辅助计算。

## 文档

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](src/reaper/)
- [Tests and computational evidence](src/reaper/k3_radix_arithmetic_tests.rpr)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## 可选原生计算

可单独配置可选原生计算提供程序：

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## 参与贡献与许可

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>

## 视觉识别与证据

封面是品牌编辑视觉，并非数学图表或实验结果。示意图用于解释定义和关系；计算图表必须注明实现方式、精度、有限定义域、参数和复现种子。有限计算可以反驳某个主张，也可以确认已测试的情形，但即使结果可重复，也不能因此自动成为一般性证明。

---

> 千级成流，循序见理。
