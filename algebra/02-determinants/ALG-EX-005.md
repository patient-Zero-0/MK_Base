---
title: "广义 Vandermonde 型行列式的计算"
type: example
id: ALG-EX-005
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Vandermonde
  - 初等对称多项式
depends:
  - ALG-DEF-014
  - ALG-THM-010
  - ALG-THM-013
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2"
difficulty: 3
illustrates:
  - ALG-THM-013
related:
  - ALG-DEF-014
  - ALG-EX-020
  - ALG-PROB-022
corollaries: []
applications: []
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

<!-- markdownlint-disable MD029 -->

1. 计算四阶行列式

$$
D = \det\begin{pmatrix}
1 & a & a^2 & a^4 \\
1 & b & b^2 & b^4 \\
1 & c & c^2 & c^4 \\
1 & d & d^2 & d^4
\end{pmatrix}.
$$

2. 计算三阶行列式

$$
D_3 = \det\begin{pmatrix}
1 & 1 & 1 \\
x_1 & x_2 & x_3 \\
x_1^3 & x_2^3 & x_3^3
\end{pmatrix}.
$$

<!-- markdownlint-enable MD029 -->

## 分析

两个行列式都"几乎"是 Vandermonde 行列式：第 1 题的标准形式应有第 4 列 $x^3$，题目却给出 $x^4$；第 2 题的标准形式应有第 3 行 $x^2$，题目却给出 $x^3$。因此不能直接套 [[ALG-THM-013]] 的求值公式。

关键观察：**缺项的高次幂可以用低次幂线性表示**。具体来说，用 Newton 恒等式把高次幂写成标准幂的线性组合，再用行列式对列的（或行的）多线性（[[ALG-THM-010]] 性质 2），把"缺项列"改写成若干"标准列"的线性组合。凡是与其他列重复的项，行列式为零；只剩系数乘以标准 Vandermonde 行列式这一项。

第 1 题中 $a, b, c, d$ 的初等对称多项式为 $e_1 = a + b + c + d$，$e_2 = ab + ac + ad + bc + bd + cd$，等等。由 Newton 恒等式，对每个 $x \in \{a, b, c, d\}$ 都有
$$
x^4 = e_1 x^3 - e_2 x^2 + e_3 x - e_4.
$$
第 2 题同理，对每个 $x_i$ 有 $x_i^3 = (x_1 + x_2 + x_3)x_i^2 - (x_1x_2 + x_1x_3 + x_2x_3)x_i + x_1x_2x_3$。

## 解答

**第 1 题。** 记 $V_4 = V_4(a, b, c, d)$ 为标准 Vandermonde 行列式（[[ALG-DEF-014]]）。把第 4 列写成
$$
C_4 = e_1 C_3 - e_2 C_2 + e_3 C_1 - e_4 C_0,
$$
其中 $C_j$ 表示第 $j+1$ 列（即 $x^j$ 列）。由行列式对第 4 列的线性性，$D$ 是四个行列式的线性组合。其中后三个行列式分别含有与 $C_2$、$C_1$、$C_0$ 重复的列，行列式为零（[[ALG-THM-010]] 性质 4）；只有第一项留下：
$$
D = e_1 \det(C_0, C_1, C_2, C_3) = (a + b + c + d)\, V_4.
$$
由 [[ALG-THM-013]]，
$$
D = (a + b + c + d)\prod_{1 \leq i < j \leq 4}(x_j - x_i),
$$
其中 $x_1 = a$，$x_2 = b$，$x_3 = c$，$x_4 = d$。

**第 2 题。** 把第 3 行写成第 1、2 行的线性组合：
$$
R_3 = s_1 R_2 - s_2 R_1 + s_3 R_0,
$$
其中 $s_1 = x_1 + x_2 + x_3$，$s_2 = x_1x_2 + x_1x_3 + x_2x_3$，$s_3 = x_1x_2x_3$，$R_0, R_1, R_2$ 分别是以 $x^0, x^1, x^2$ 为元素的行。由行多线性，$D_3$ 是三个行列式的线性组合；后两个行列式各有两行重复，为零；于是
$$
D_3 = s_1 \det\begin{pmatrix} 1 & 1 & 1 \\ x_1 & x_2 & x_3 \\ x_1^2 & x_2^2 & x_3^2 \end{pmatrix} = (x_1 + x_2 + x_3) V_3(x_1, x_2, x_3).
$$
再由 [[ALG-THM-013]] 得
$$
D_3 = (x_1 + x_2 + x_3)(x_2 - x_1)(x_3 - x_1)(x_3 - x_2).
$$
取 $x_1 = 1, x_2 = 2, x_3 = 3$ 检验：右端为 $6 \cdot 1 \cdot 2 \cdot 1 = 12$，直接计算左端矩阵的行列式也得 $12$。$\blacksquare$

## 关键技巧

- **缺项即线性组合**：把高次幂写成标准幂的线性组合，再用行列式对列（行）的线性性拆开，是处理广义 Vandermonde 型行列式的通法。
- **重复列（行）归零**：拆分后凡出现两列（行）重复的行列式都为零，通常只剩"系数乘以标准 Vandermonde"一项。
- **符号方向**：标准 Vandermonde 的因子是 $x_j - x_i$（$i < j$），第 2 题的答案中因子顺序要与之匹配。
- **代特殊值检验**：取具体数值验证，能迅速发现符号或因子顺序错误。

## 变式

- **变式 1**：计算标准 Vandermonde 行列式 $V_4(1, 2, 3, 4)$。提示：直接代入 [[ALG-THM-013]]，结果为 $12$。
- **变式 2**：把第 1 题的第 4 列改为 $x^3$，其余不变，求 $D$。提示：此时就是标准 Vandermonde，$D = V_4(a,b,c,d)$。
- **变式 3**：把第 1 题的第 4 列改为 $x^5$，证明 $D = (e_1^2 - e_2)V_4$。提示：先用 Newton 恒等式把 $x^5$ 表成 $1, x, x^2, x^3$ 的线性组合，再仿照解答取系数。

## 链接

- 演示定理：[[ALG-THM-013]] Vandermonde 行列式求值
- 前置：[[ALG-DEF-014]] Vandermonde 行列式、[[ALG-THM-010]] 行列式基本性质
- 相关例题：[[ALG-EX-020]] Vandermonde 与多项式插值
- 综合练习：[[ALG-PROB-022]] 行列式计算综合
