---
title: "Laplace 定理（按 k 行展开）"
type: theorem
id: ALG-THM-014
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Laplace
  - 按k行展开
  - 子式
depends:
  - ALG-DEF-010
  - ALG-DEF-012
  - ALG-THM-010
  - ALG-THM-011
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.3"
difficulty: 4
related:
  - ALG-DEF-012
  - ALG-EX-023
  - ALG-THM-011
corollaries: []
applications:
  - "数值分析：分块矩阵的行列式通过 Schur 补计算，其理论基础就是按块展开"
  - "结构工程：分块刚度矩阵的行列式分解为子块行列式之积，用于稳定性与模态分析"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 条件

设 $A = (a_{ij})$ 是数域 $K$ 上的 $n$ 阶方阵，$1 \leq k \leq n$。固定 $k$ 个行指标 $i_1 < \cdots < i_k$，记 $I = \{i_1, \ldots, i_k\}$。

## 结论

记 $M\begin{pmatrix} I \\ J \end{pmatrix}$ 为由行组 $I$、列组 $J$ 交叉元素构成的 $k$ 阶子式，$M'\begin{pmatrix} I \\ J \end{pmatrix}$ 为其余子式（删去这些行、列后的 $(n-k)$ 阶子式，行列均按自然顺序排列）。则
$$
\det A = \sum_{\substack{J \subseteq \{1, \ldots, n\} \\ |J| = k}} (-1)^{(i_1 + \cdots + i_k) + (j_1 + \cdots + j_k)} M\begin{pmatrix} I \\ J \end{pmatrix} M'\begin{pmatrix} I \\ J \end{pmatrix},
$$
求和跑遍全部 $\dbinom{n}{k}$ 个 $k$ 元列指标组 $J = \{j_1 < \cdots < j_k\}$。即：**行列式等于固定 $k$ 行的全部 $k$ 阶子式与其代数余子式乘积之和**。$k = 1$ 时退化为 [[ALG-THM-011]]，$k = n$ 时只有一项 $\det A$。

## 几何/直觉理解

按一行展开把 $n$ 维体积分解为"每条边在某个方向的分量乘以 $(n-1)$ 维底体积"；按 $k$ 行展开把分解推进到 $k$ 维：选定 $k$ 条边后，$n$ 维体积按这 $k$ 条边在 $\binom{n}{k}$ 个 $k$ 维方向组合上的投影体积来拆。

符号 $(-1)^{\sum i + \sum j}$ 仍是"搬运费"：把选定的 $k$ 行整体搬到最前、$k$ 列整体搬到最左，共需 $\sum(i_t - t) + \sum(j_t - t)$ 次相邻交换，其奇偶性恰为 $\sum i_t + \sum j_t$ 的奇偶性。与逐行展开 $k$ 次不同，按 $k$ 行展开把所有带相同列组的项**合并**成子式乘互补子式的形式，当 $A$ 有整块零区域时计算量骤减。

## 证明

**第一步（分块置换的符号引理）。** 设 $\pi \in S_n$ 满足 $\pi(I) = J$（作为集合）。记 $\pi_I$ 为把 $\pi$ 限制在 $I$ 上、按 $I$ 与 $J$ 的自然顺序重编号得到的 $\{1, \ldots, k\}$ 上的排列，$\pi_{I^c}$ 为补集上类似的排列。则
$$
\operatorname{sgn}(\pi) = (-1)^{\sum I + \sum J} \operatorname{sgn}(\pi_I)\operatorname{sgn}(\pi_{I^c}).
$$
*证明：* 取置换 $\alpha$ 把 $I$ 的元素按递增顺序送到 $1, \ldots, k$、把 $I^c$ 送到 $k+1, \ldots, n$；取置换 $\beta$ 对 $J$ 作同样处理。则 $\pi' = \beta \circ \pi \circ \alpha^{-1}$ 把 $\{1, \ldots, k\}$ 与 $\{k+1, \ldots, n\}$ 各自映入自身，即分块对角排列 $\pi_I \oplus \pi_{I^c}$。由符号对复合的乘性（[[ALG-DEF-009]] 性质 4）与 $\operatorname{sgn}(\alpha^{-1}) = \operatorname{sgn}(\alpha)$，
$$
\operatorname{sgn}(\pi') = \operatorname{sgn}(\beta)\operatorname{sgn}(\pi)\operatorname{sgn}(\alpha) = \operatorname{sgn}(\pi_I)\operatorname{sgn}(\pi_{I^c}).
$$
另一方面，把 $I$ 的元素递增地搬到前 $k$ 位需 $\sum I - \frac{k(k+1)}{2}$ 次相邻交换，故 $\operatorname{sgn}(\alpha)\operatorname{sgn}(\beta) = (-1)^{\sum I + \sum J}$。代入即得引理。

**第二步（按列组分解求和）。** 由完全展开定义按 $\pi(I) = J$ 分组。固定 $J$，满足 $\pi(I) = J$ 的 $\pi$ 与"$\pi_I$ 与 $\pi_{I^c}$ 的一对搭配"一一对应；由引理，每个 $\pi$ 对应的项等于 $(-1)^{\sum I + \sum J}$ 乘以两个排列项的乘积。对 $\pi_I$ 求和恰得 $k$ 阶子式，对 $\pi_{I^c}$ 求和恰得余子式，相乘再对 $J$ 求和即得结论。$\blacksquare$

## 常见错误

- ✗ 漏掉符号 $(-1)^{\sum I + \sum J}$。反例：$n = 3$、$I = \{1, 2\}$、$J = \{1, 3\}$ 时子式为 $a_{11}a_{23} - a_{13}a_{21}$，余子式为 $a_{32}$，符号为 $(-1)^{(1+2)+(1+3)} = -1$；漏符号会使展开结果与三阶行列式不符。
- ✗ 把"按 $k$ 行展开"理解为逐行展开 $k$ 次再相乘，导致重复计数；应枚举全部 $\binom{n}{k}$ 个列组，每列组只贡献一项。

## 推论与应用

- **分块三角行列式**：若 $A = \begin{pmatrix} B & C \\ 0 & D \end{pmatrix}$，$B$ 为 $m$ 阶、$D$ 为 $(n-m)$ 阶，取 $k = m$、$I = \{1, \ldots, m\}$，只有 $J = \{1, \ldots, m\}$ 对应子式可能非零，符号为 $+1$，故 $\det A = \det B \det D$。

## 链接

- 前置：[[ALG-DEF-012]]、[[ALG-THM-011]]
- 应用：[[ALG-THM-015]]、[[ALG-EX-023]]

## 跨专业应用

- **数值分析**：分块矩阵的行列式通过 Schur 补计算，如 $\det\begin{pmatrix} B & C \\ 0 & D \end{pmatrix} = \det B \det D$，这是大规模稀疏矩阵行列式算法与块消元法的理论基础
- **结构工程**：有限元方法得到的刚度矩阵按自由度分块，整体行列式分解为各子块行列式之积，用于判定结构稳定性与计算模态
