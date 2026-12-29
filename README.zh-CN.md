# K3 位置记数系统数学研究资料库 / 精确有限参考实现

<p align="center"><strong>Kaskad 是可追溯的研究资料库，用于组织定义、假设、主张、证明义务、反例、可复现计算和面向读者的出版内容。</strong></p>
<p align="center">[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)</p>
<p align="center"><sub>SOVEREIGN EDITION 2027 · K3 RESEARCH ARCHIVE</sub></p>

## 1. 🜏 本体契约

参考计算在文档规定的有限范围内本地精确执行。Python 3.11+ 和可选 CMake 工具是明确依赖。有限 K3 运算不需要云服务；计算不能证明无界数学命题。

## 2. ⚔️ 主权宣言

- K3 基数为 `1000 = 10³`。
- `k` 分隔位置组，不是乘法符号。
- 保留规范表示所需的零填充。
- 精确有限运算与浮点近似严格区分。
- 计算、猜想、定理和独立审查保持不同认识论状态。

## 3. 🩸 血契规范

当前：规范语法、精确有限 Python 运算、主张记录和可复现证据。下一阶段：更严谨的形式证明链接和反例覆盖。Ω：构建机器可检查的研究资料库，使每项主张都关联假设、推导、审查状态和有限证据。

## 4. 🔮 Ω 阶段路线图

通过 pip 安装 Python 参考包。静态网站在本地提供；原生 C 工具使用独立 CMake 构建。不宣称自编译编译器。

## 5. ⚙️ 自举链

python -m pip install -e .
python -m http.server 8080 --directory site
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure

~~~sh
| 非规范位置输入 | 解析规范分组并验证有限范围内的系数。 | 解析器正确不等于数学定理成立。 |
| 溢出 / 规范化漂移 | 使用精确整数或有理运算，并测试规范化向量。 | 不要外推到未测试范围。 |
| 认识论夸大 | 将主张关联到假设、证明义务、反例和审查状态。 | 有限计算不是无界证明。 |
~~~

## 6. 🛡️ 威胁模型矩阵

一致性路径包括 Python 测试、K3 规范 parse/format/运算向量、原生 CMake 测试和可复现有限实验。测试通过不能证明定理。

## 7. 📐 一致性向量

python -m pytest
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure

~~~sh
K3 有限值由基数 1000 的位置组表示；每个规范系数在 0..999 之间，并乘以对应的 1000 次幂。K3-TI 有限测度操作使用精确有理数运算。连续积分和浮点近似不属于该精确 API。
~~~

命令定义验证路径，但不承诺通用通过率。请针对精确 commit 查看 CI。

## 8. 🗣️ 错误方言

Dark Architect / Mathematical Archive：深墨色、纸白符号、克制的黄铜索引和严谨表格；仅在有助于理解证明或数据关系时使用图示。

保留原生异常、解析位置、出错值和操作上下文；不要虚构 K3 稳定错误 ID。

## 9. 🧬 ABI / 类型代数

Kaskad 是独立数学参考资料。其源代码树也作为普通跟踪树纳入 Duck 联邦；这只是源代码组织，不是运行时依赖。Reaper 或 Builder-UPT 可协助运行检查，但不拥有数学真理。

## 10. ⏳ 时间锚点

- Anchor date: **2026-12-28**
- Baseline commit: `18aad90516bb2f9d0cd1d7f48ab00e65f9c940b2`
- Git tree object: `f59d9e0647ba7d3ac7e8c1fd3da2a41cfaf4f8ce`

Git commit 和 tree ID 标识精确基线，是原生 Git 对象 ID，不是虚构的 SHA-3 哈希。

## 11. 🎭 美学原型

不把有限实验描述成普遍证明。不将猜想静默升级为定理。不宣称未经支持的浮点属性。网站摘要不能替代规范研究记录。不虚构同行评审。

## 12. 🔄 生态共生

Apache License 2.0。保留 LICENSE、NOTICE 和署名。引用作品、嵌入资源及第三方数据可能具有独立权利；代码许可证不会消除这些权利。

## 13. 🪦 反模式墓园

[研究索引](docs/INDEX.md) · [K3 规范语法](docs/K3_CANONICAL_SYNTAX.md) · [主张注册表](docs/K3_CLAIM_REGISTRY.json) · [形式证明框架](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [反例](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)

## 14. 📜 许可证即契约

undefined

## 15. ✍️ 作者签名

仓库所有者 / 维护者标识：`Ivan-VHS`。本文不声明个人 GPG 指纹；请通过 GitHub 元数据核验签名。

**Maintainer seal:** Ivan-VHS · Kaskad · Sovereign Edition 2027

---

<p align="center"><sub>Definitions before claims. Proof before certainty. Computation with declared scope.</sub></p>
