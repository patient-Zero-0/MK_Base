---
title: "按行（列）展开（Laplace 一行展开）"
type: theorem
id: ALG-THM-011
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Laplace展开
  - 代数余子式
depends:
  - ALG-DEF-010
  - ALG-DEF-011
  - ALG-THM-010
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.3"
difficulty: 3
related:
  - ALG-DEF-015
  - ALG-THM-014
  - ALG-THM-016
corollaries:
  - ALG-THM-014
  - ALG-THM-016
applications:
  - "符号计算：计算机代数系统按含零最多的行（列）递归展开，实现符号行列式的降阶计算"
  - "数值分析：稀疏矩阵按稀疏行展开可显著减少计算量，是稀疏行列式算法的基础"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 条件

设 $A$ 是数域 $K$ 上的 $n$ 阶方阵（$n \geq 2$），$A_{ij}$ 是元素 $a_{ij}$ 的代数余子式（[[ALG-DEF-011]]）。

## 结论

对任意固定的行指标 $i$，有**按第 $i$ 行展开**公式
$$
\det A = \sum_{j=1}^{n} a_{ij} A_{ij};
$$
对任意固定的列指标 $j$，有**按第 $j$ 列展开**公式
$$
\det A = \sum_{i=1}^{n} a_{ij} A_{ij}.
$$
还有**异行（列）展开为零**：$i \neq k$ 时 $\sum_{j=1}^{n} a_{ij} A_{kj} = 0$；$j \neq k$ 时 $\sum_{i=1}^{n} a_{ij} A_{ik} = 0$。合并写作
$$
\sum_{j=1}^{n} a_{ij} A_{kj} = \delta_{ik} \det A, \qquad \sum_{i=1}^{n} a_{ij} A_{ik} = \delta_{jk} \det A,
$$
其中 $\delta_{ik}$ 在 $i = k$ 时为 $1$、否则为 $0$。

## 几何/直觉理解

按第 $i$ 行展开，是把第 $i$ 条边按各坐标方向分解为分量 $a_{i1}, \ldots, a_{in}$，每个分量乘上它对应的 $(n-1)$ 维底面体积（代数余子式）后再相加，即"底面积乘高"在 $n$ 维、底面带符号情形的推广。

异行展开为零则对应：把第 $i$ 行的加权和套到第 $k$ 行上，等于计算一个"第 $k$ 行被第 $i$ 行替换"的矩阵的行列式；该矩阵有两行相同，体积退化，结果只能是零（[[ALG-THM-010]] 性质 4）。这一条与按行展开合起来，正是伴随矩阵恒等式 $A A^* = (\det A)I$ 的来源。

展开式的主要作用是**降阶**：$n$ 阶行列式化为 $n$ 个 $(n-1)$ 阶行列式的线性组合。

## 证明

**第一步（符号分解引理）。** 设 $\pi \in S_n$，$\pi(i) = j$。删去第 $i$ 个行指标与第 $j$ 个列指标，把剩下的行、列按自然顺序重编号，得排列 $\sigma \in S_{n-1}$。则
$$
\operatorname{sgn}(\pi) = (-1)^{i+j}\operatorname{sgn}(\sigma).
$$
*证明：* 记逆序数为 $\tau$。$S_n$ 中涉及第 $i$ 个位置的逆序对数为
$$
A = \#\{q > i : \pi(q) < j\}, \qquad B = \#\{p < i : \pi(p) > j\},
$$
其余逆序对与 $\sigma$ 的逆序对一一对应，故 $\tau(\pi) = \tau(\sigma) + A + B$。又
$$
A + B = (i-1) + (j-1) - 2\#\{q < i : \pi(q) < j\} \equiv i + j \pmod{2},
$$
故 $\operatorname{sgn}(\pi) = (-1)^{i+j}\operatorname{sgn}(\sigma)$。

**第二步（按行展开）。** 由完全展开定义按 $\pi(i) = j$ 分组：
$$
\det A = \sum_{j=1}^{n} a_{ij} \sum_{\substack{\pi \in S_n \\ \pi(i) = j}} \operatorname{sgn}(\pi) \prod_{k \neq i} a_{k,\pi(k)}.
$$
固定 $\pi(i) = j$，由引理 $\operatorname{sgn}(\pi) = (-1)^{i+j}\operatorname{sgn}(\sigma)$，而乘积恰为余子式 $M_{ij}$ 展开式中 $\sigma$ 对应的项，故内层和等于 $(-1)^{i+j}\det M_{ij} = A_{ij}$，即得按行展开。

**第三步（列展开与异行展开）。** 列展开由 $\det(A^\top) = \det A$（[[ALG-THM-010]] 性质 1）化归。异行展开：把 $A$ 的第 $k$ 行替换成第 $i$ 行得 $B$，按 $B$ 的第 $k$ 行展开得 $\det B = \sum_j a_{ij} A_{kj}$（删去第 $k$ 行、第 $j$ 列后 $B$ 与 $A$ 相同，代数余子式不变）；但 $B$ 的第 $i,k$ 两行相同，$\det B = 0$。异列展开同理。$\blacksquare$

## 常见错误

- ✗ 漏掉符号 $(-1)^{i+j}$，直接用余子式 $M_{ij}$ 展开。反例：二阶时正确展开为 $a_{11}a_{22} - a_{12}a_{21}$，若写成 $a_{11}M_{11} + a_{12}M_{12}$ 会多出 $a_{12}a_{21}$。
- ✗ 展开时各项混用不同行（列）。展开公式要求所有项取自同一行或同一列。
- ✗ 把异行展开误记成等于 $\det A$。反例：$A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$，则 $1 \cdot A_{21} + 2 \cdot A_{22} = -2 + 2 = 0$。

## 推论与应用

- **Cramer 法则**：$\det A \neq 0$ 时 $Ax = b$ 的解满足 $x_j = \det A_j/\det A$，见 [[ALG-THM-016]]。
- **伴随矩阵恒等式**：按行展开给出 $A A^*$ 的对角元为 $\det A$，异行展开给出非对角元为 $0$，故 $A A^* = (\det A)I$（[[ALG-DEF-015]]、[[ALG-THM-017]]）。
- **Laplace 定理**：迭代使用一行展开即得按 $k$ 行展开，见 [[ALG-THM-014]]。
- **在例题与习题中应用**：[[ALG-EX-004]] 降阶展开、[[ALG-PROB-005]] 三对角递推、[[ALG-PROB-022]] 综合计算。

## 链接

- 前置：[[ALG-DEF-010]]、[[ALG-DEF-011]]、[[ALG-THM-010]]
- 推广：[[ALG-THM-014]] Laplace 定理（按 $k$ 行展开）
- 例题：[[ALG-EX-004]]

## 跨专业应用

- **符号计算**：符号矩阵行列式优先选含零最多、结构最简单的行（列）递归展开，把 $n$ 阶问题化为 $n-1$ 阶子问题，是最直接的符号行列式算法
- **数值分析**：稀疏矩阵的行（列）中大量元素为零，按稀疏行展开只产生少量非零项，配合消元可显著降低稀疏行列式的计算量
