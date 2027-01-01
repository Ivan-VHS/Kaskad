<div align="center">
<img src="assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />

# Kaskad — Vyunenko Theory K3 研究资料库

**以 1000 为基数的有限级联算术、形式化命题与可复现计算模型。**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Research-mathematics-171717?style=for-the-badge" alt="数学研究" />
<img src="https://img.shields.io/badge/Core-radix_1000-f0c94a?style=for-the-badge" alt="基数 1000" />
<img src="https://img.shields.io/badge/Methods-proofs%20%7C%20code%20%7C%20evidence-171717?style=for-the-badge" alt="证明、代码与证据" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="四种语言" />
</div>

Kaskad 将 Vyunenko Theory K3 研究计划整理为定义、形式化命题、证明义务、参考实现和可复现实验。读者可以并行检查数学模型及其计算行为。

## Unified Cascade Theory — KASKAD-UCT

KASKAD-UCT 是一种类型化元理论，通过明确且有证据支持的桥接关系连接独立定义的数学理论。它统一研究资料库，但不会将不同领域强行压缩为人为的单一公理系统。

- **基础：**以 1000 为基数的有限级联数及其算术。
- **形式结构：**定义、假设、定理、证明义务与开放问题。
- **计算证据：**参考代码、精确有限测试与可复现实验。
- **理论桥接：**不同数学领域之间的类型化关系。
- **研究库：**版本化手稿、注册表和机器可读元数据。

## 研究对象

对于基数 B = 1000，有限级联数表示为：

`N = Σ(aᵢ × 1000ⁱ)`

符号 **k** 用于分隔相邻的千进制位置组；它是组分隔符，而不是乘号。

## 研究流程

定义对象 → 记录假设 → 提出命题 → 列出证明义务 → 检验有限情况 → 发布证据与状态。

<img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad 研究网站截图" width="100%" />

## 快速开始

研究 `.rpr` 模块需要 Reaper CLI/runtime；原生计算工具链按需单独安装。

```bash
reaper reaper/k3_radix_arithmetic.rpr
reaper reaper/k3_radix_arithmetic_tests.rpr
```

原生组件可使用 CMake 3.16+ 和兼容的 C/C++ 工具链单独配置：

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## 证据规范

定义、形式证明、有限计算测试和经验数据属于不同类型的支持。有限测试通过并不构成一般定理的证明；每项命题都应关联当前证明状态和未解决义务。

## 文档

- [统一理论与第二卷手稿](docs/KASKAD_UNIFIED_THEORY.md)
- [机器可读理论注册表](docs/KASKAD_UNIFIED_THEORY_REGISTRY.v1.json)
- [Vyunenko Theory K3 基础理论](docs/VYUNENKO_THEORY.md)
- [应用模型](docs/07-applied-models/)
- [文档索引](docs/README.md)
- [引用元数据](CITATION.cff)
- [作者与来源记录](AUTHORS.md)

## 项目维护者

[ Ivan-VHS ](https://github.com/Ivan-VHS) · [许可证](LICENSE)
