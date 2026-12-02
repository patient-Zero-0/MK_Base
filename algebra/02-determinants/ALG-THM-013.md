---
title: "Vandermonde 行列式求值"
type: theorem
id: ALG-THM-013
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Vandermonde
  - 求值公式
  - 归纳法
depends:
  - ALG-DEF-010
  - ALG-DEF-014
  - ALG-THM-010
  - ALG-THM-012
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2"
difficulty: 3
related:
  - ALG-EX-005
  - ALG-EX-020
corollaries: []
applications:
  - "数值分析：多项式插值的唯一性等价于 Vandermonde 行列式非零，是插值理论的代数基础"
  - "编码理论：Reed–Solomon 码的校验矩阵取 Vandermonde 型，不同求值点保证最大距离可分性"
  - "密码学：Shamir 门限秘密共享的唯一恢复性由 Vandermonde 行列式非零保证"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 条件

设 $x_1, x_2, \ldots, x_n$ 是数域 $K$ 中的 $n$ 个数（$n \geq 1$），$V_n(x_1, \ldots, x_n)$ 是按 [[ALG-DEF-014]] 定义的 Vandermonde 行列式，其第 $i$ 行为 $(1, x_i, x_i^2, \ldots, x_i^{n-1})$。

## 结论

$$
V_n(x_1, \ldots, x_n) = \prod_{1 \leq i < j \leq n} (x_j - x_i),
$$
乘积共 $\dfrac{n(n-1)}{2}$ 个因子。在数域上，
$$
V_n(x_1, \ldots, x_n) = 0 \iff \text{存在 } i < j \text{ 使 } x_i = x_j,
$$
即 Vandermonde 行列式非零当且仅当 $x_1, \ldots, x_n$ 两两不同。

## 几何/直觉理解

把每个 $x_i$ 看成一个"探针"，它的指纹是 $(1, x_i, x_i^2, \ldots, x_i^{n-1})$；Vandermonde 行列式衡量这 $n$ 个指纹的独立程度。求值公式说明：独立程度恰好等于所有点对距离的连乘积。任意一对点重合就有一个因子为零，整个行列式归零；点两两不同时每对都贡献非零因子，行列式非零。

这也解释了一个常见现象：点彼此越接近，因子越小，行列式越接近零，以 Vandermonde 矩阵为系数矩阵的方程组越病态。插值多项式在理论上唯一存在，但直接解 Vandermonde 系统数值不稳定，数值分析因而改用 Newton 差商。

## 证明

对阶数 $n$ 做归纳。

**奠基。** $n = 1$ 时 $V_1 = 1$（空乘积约定为 $1$），$n = 2$ 时 $V_2 = x_2 - x_1$，结论成立。

**归纳步。** 设 $n \geq 3$ 且结论对 $n-1$ 阶成立。对 $V_n$ 依次做列变换（从右往左，保证用到的前一列仍为原列）：
$$
C_j \leftarrow C_j - x_1 C_{j-1}, \qquad j = n, n-1, \ldots, 2.
$$
每一步都是把一列的倍数加到另一列，由 [[ALG-THM-012]]（列变换版本）行列式不变。变换后第 $1$ 行为 $(1, 0, \ldots, 0)$，第 $i$ 行（$i \geq 2$）第 $j$ 列（$j \geq 2$）为
$$
x_i^{j-1} - x_1 x_i^{j-2} = x_i^{j-2}(x_i - x_1).
$$
由 [[ALG-THM-011]] 按第 $1$ 行展开（该行只有非零元 $1$，代数余子式为 $+1$），$V_n$ 等于右下角 $(n-1)$ 阶子式的行列式。该子矩阵每行含公因子 $(x_i - x_1)$，用 [[ALG-THM-010]] 性质 2 逐行提出：
$$
V_n = \left(\prod_{i=2}^{n} (x_i - x_1)\right) V_{n-1}(x_2, \ldots, x_n).
$$
由归纳假设 $V_{n-1}(x_2, \ldots, x_n) = \prod_{2 \leq i < j \leq n}(x_j - x_i)$，两部分相乘恰为全部 $1 \leq i < j \leq n$ 的因子之积。$\blacksquare$

## 常见错误

- ✗ 把因子顺序写反：记成 $\prod_{i<j}(x_i - x_j)$。反例：$n = 2$ 时 $V_2 = x_2 - x_1$，写成 $x_1 - x_2$ 就相差一个负号；一般地两种写法相差 $(-1)^{n(n-1)/2}$。
- ✗ 认为 $V_n = 0$ 要求所有 $x_i$ 相等。反例：$x = (1, 1, 2)$ 只有一对相同，但 $V_3 = 0$；只要**存在一对**相同就足以归零。
- ✗ 漏因子：$n$ 阶乘积共有 $n(n-1)/2$ 个因子，$n = 4$ 时有 $6$ 个，漏掉任何一对都会出错。
- ✗ 混淆按行排幂与按列排幂的约定。转置形式由 $\det A^\top = \det A$ 知结论不变；但若采用降幂排列，则多出因子 $(-1)^{n(n-1)/2}$（见 [[ALG-DEF-014]] 的约定说明）。

## 推论与应用

- **Vandermonde 矩阵可逆判据**：$x_1, \ldots, x_n$ 两两不同时 Vandermonde 矩阵可逆，否则奇异，这是插值问题存在唯一解的代数表述。
- **插值多项式的唯一性**：给定 $n$ 个互异点与任意函数值，存在唯一一个次数小于 $n$ 的多项式经过这些点，系数由 Cramer 法则（[[ALG-THM-016]]）给出，分母恰为 Vandermonde 行列式。
- **广义 Vandermonde 型计算**：幂次有缺项时先用初等对称多项式（Newton 恒等式）把缺项列表示为标准列的线性组合，再化为标准 Vandermonde，见 [[ALG-EX-005]]。

## 链接

- 前置：[[ALG-DEF-014]]、[[ALG-THM-010]]
- 关键工具：[[ALG-THM-012]]、[[ALG-THM-011]]
- 例题：[[ALG-EX-005]]、[[ALG-EX-020]]

## 跨专业应用

- **数值分析**：多项式插值的存在唯一性由 Vandermonde 行列式非零保证；直接求解 Vandermonde 系统数值不稳定，实际计算使用 Newton 差商或重心插值公式
- **编码理论**：Reed–Solomon 码以不同求值点上的 Vandermonde 型矩阵为生成或校验矩阵，任意不同的点保证任意 $k$ 列线性无关，从而获得最大距离可分性，广泛用于磁盘阵列与二维码纠错
- **密码学**：Shamir 门限秘密共享把秘密编码为次数 $t-1$ 的多项式常数项，分发 $n$ 个点的值；恢复时用 Lagrange 插值，其唯一性由 Vandermonde 行列式非零保证
