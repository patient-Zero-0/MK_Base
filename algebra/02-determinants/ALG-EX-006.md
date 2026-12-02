---
title: "用 Cramer 法则解三元线性方程组"
type: example
id: ALG-EX-006
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Cramer法则
  - 线性方程组
  - 代数余子式
depends:
  - ALG-DEF-015
  - ALG-THM-011
  - ALG-THM-016
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4"
difficulty: 3
illustrates:
  - ALG-THM-016
related:
  - ALG-THM-017
  - ALG-EX-031
  - ALG-PROB-007
corollaries: []
applications: []
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

用 Cramer 法则解线性方程组
$$
\begin{cases}
x_1 + x_2 + x_3 = 6, \\
2x_1 - x_2 + x_3 = 3, \\
x_1 + 3x_2 - 2x_3 = 1.
\end{cases}
$$

## 分析

方程组有 $3$ 个未知数、$3$ 个方程，系数矩阵 $A = (a_{ij})$ 为方阵，符合 [[ALG-THM-016]] 的前提要求。第一步必须先算 $\det A$：只有 $\det A \neq 0$ 才能用 Cramer 法则并保证解唯一；若 $\det A = 0$，则要用秩的方法另行讨论。

计算时不必分别独立地算 $4$ 个行列式。注意到 $A_j$ 与 $A$ 只有第 $j$ 列不同，而 $A_j$ 按第 $j$ 列展开时用到的代数余子式恰好就是 $A$ 的同一列代数余子式：
$$
\det A_j = \sum_{i=1}^{3} b_i A_{ij}.
$$
因此可以**先一次性算出 $A$ 的全部 $9$ 个代数余子式**，再与常数列 $b$ 做点积，得到三个分子，既省计算又能相互核对。

## 解答

**解：** 系数矩阵与常数列为
$$
A = \begin{pmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 1 & 3 & -2 \end{pmatrix},
\qquad b = \begin{pmatrix} 6 \\ 3 \\ 1 \end{pmatrix}.
$$
先算 $\det A$：把第 1 行的 $-2$ 倍、$-1$ 倍分别加到第 2、3 行，再按第 1 列展开：
$$
\det A = \det\begin{pmatrix} 1 & 1 & 1 \\ 0 & -3 & -1 \\ 0 & 2 & -3 \end{pmatrix} = 1 \cdot \big[(-3)(-3) - (-1)(2)\big] = 11 \neq 0.
$$
故方程组有唯一解。计算 $A$ 的代数余子式（$A_{ij} = (-1)^{i+j}M_{ij}$）：
$$
\begin{aligned}
A_{11} &= -1, & A_{12} &= 5, & A_{13} &= 7, \\
A_{21} &= 5, & A_{22} &= -3, & A_{23} &= -2, \\
A_{31} &= 2, & A_{32} &= 1, & A_{33} &= -3.
\end{aligned}
$$
用按第 1 行展开核对：$\det A = 1 \cdot (-1) + 1 \cdot 5 + 1 \cdot 7 = 11$，与上面一致。由 Cramer 法则，三个分子分别为
$$
\det A_1 = \sum_{i=1}^{3} b_i A_{i1} = 6 \cdot (-1) + 3 \cdot 5 + 1 \cdot 2 = 11,
$$
$$
\det A_2 = \sum_{i=1}^{3} b_i A_{i2} = 6 \cdot 5 + 3 \cdot (-3) + 1 \cdot 1 = 22,
$$
$$
\det A_3 = \sum_{i=1}^{3} b_i A_{i3} = 6 \cdot 7 + 3 \cdot (-2) + 1 \cdot (-3) = 33.
$$
因此
$$
x_1 = \frac{11}{11} = 1, \qquad x_2 = \frac{22}{11} = 2, \qquad x_3 = \frac{33}{11} = 3.
$$
代回原方程组检验：$1 + 2 + 3 = 6$，$2 \cdot 1 - 2 + 3 = 3$，$1 + 3 \cdot 2 - 2 \cdot 3 = 1$，三式全部成立。$\blacksquare$

## 关键技巧

- **先判可解性**：算 $\det A$，非零才可用 Cramer 法则，同时立即确认解唯一。
- **用伴随矩阵式的点积算分子**：$\det A_j = \sum_i b_i A_{ij}$，只需算一次代数余子式矩阵即可得到全部三个分子。
- **按零多的行（列）算余子式**：二阶余子式直接算，符号按 $(-1)^{i+j}$ 的棋盘规则确定。
- **代回检验**：三元方程组代回三个方程即可完整验证答案，比重新计算更可靠。

## 变式

- **变式 1**：用 Cramer 法则解 $\begin{cases} x_1 + x_2 = 3, \\ 2x_1 - x_2 = 0. \end{cases}$ 提示：$\det A = -3$，$\det A_1 = -3$，$\det A_2 = -6$，故 $x_1 = 1$，$x_2 = 2$。
- **变式 2**：讨论含参方程组 $\begin{cases} kx_1 + x_2 = 1, \\ x_1 + kx_2 = 2 \end{cases}$ 何时有唯一解。提示：$\det A = k^2 - 1$，故 $k \neq \pm 1$ 时唯一，且 $x_1 = \dfrac{k-2}{k^2-1}$，$x_2 = \dfrac{2k-1}{k^2-1}$。
- **变式 3**：若 $\det A = 0$，Cramer 法则为什么失效？提示：此时方程组可能无解也可能有无穷多解，需比较系数矩阵与增广矩阵的秩。

## 链接

- 演示定理：[[ALG-THM-016]] Cramer 法则
- 计算工具：[[ALG-THM-011]] 按行（列）展开、[[ALG-DEF-015]] 伴随矩阵
- 相关例题：[[ALG-EX-031]] 用行列式判定矩阵可逆并求逆
- 习题：[[ALG-PROB-007]] Cramer 法则综合应用
