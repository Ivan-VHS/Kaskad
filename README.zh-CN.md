<!-- Kaskad README · 简体中文 · top-tier repository identity v1 -->
<div align="center">
<img src="assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />
<img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research site screenshot" width="100%" />

# Kaskad — Vyunenko Theory K3 研究资料库

**有限的千进制级联算术、形式化命题与可复现计算模型。**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Research-Mathematics-171717?style=for-the-badge" alt="Mathematical research corpus" />
<img src="https://img.shields.io/badge/Core-Radix%201000-d4af37?style=for-the-badge" alt="Radix 1000" />
<img src="https://img.shields.io/badge/Method-Proofs%20%7C%20Code%20%7C%20Evidence-171717?style=for-the-badge" alt="Proofs code and evidence" />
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
reaper reaper/k3_radix_arithmetic.rpr
reaper reaper/k3_radix_arithmetic_tests.rpr
```

## 证据规范

定义、形式化证明、有限计算测试和经验数据属于不同类型的支持。有限测试通过并不能证明一般定理。每项命题都必须关联当前证明状态和未完成的证明义务。

## 架构职责

Reaper `.rpr` 负责研究工作流、验证与可复现执行。数学定义、证明记录和源手稿仍是规范研究内容；原生提供程序仅用于辅助计算。

## 文档

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](reaper/)
- [Tests and computational evidence](tests/)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## 可选原生计算

可单独配置可选原生计算提供程序：

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## 参与贡献与许可

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>
