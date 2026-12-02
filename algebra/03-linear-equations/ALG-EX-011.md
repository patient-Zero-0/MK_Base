---
title: "含参数线性方程组的解的讨论"
type: example
id: ALG-EX-011
subject: algebra
chapter: 03-linear-equations
tags:
  - 线性方程组
  - 含参数
  - 分类讨论
depends:
  - ALG-THM-027
  - ALG-THM-026
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.4 例题"
difficulty: 4
illustrates:
  - ALG-THM-027
  - ALG-THM-026
related:
  - ALG-PROB-011
  - ALG-DEF-020
---

## 题目

设 $k$ 为实数，讨论 $k$ 取何值时下面的线性方程组有唯一解、无穷多解或无解，并在有解时求出全部解：

$$
\begin{cases}
x_1 + x_2 + kx_3 = 1, \\
x_1 + kx_2 + x_3 = 1, \\
kx_1 + x_2 + x_3 = 1.
\end{cases}
$$

## 分析

含参数方程组的讨论有一个标准套路：**先看“唯一解”何时发生，再单独检查参数的特殊值**。

本题系数矩阵是方阵，唯一解的条件是系数行列式不为零（[[ALG-THM-027]]）。因此先算 $\det A$，它是关于 $k$ 的多项式；解出使 $\det A = 0$ 的 $k$ 值，这些值就是需要单独讨论的“特殊参数”。对每个特殊值，把 $k$ 代回增广矩阵，比较 $\operatorname{rank}(A)$ 与 $\operatorname{rank}(A \mid b)$，判断无解还是无穷多解。注意行列式的符号不影响“是否为零”，但完整写出因式分解有助于检查。

本题还有一个可利用的对称性：三个方程的左端只差未知量的排列，右端全为 $1$。对非特殊参数，把三个方程相加可以快速得到 $x_1 + x_2 + x_3$，从而直接写出解。

## 解答

**解：** 系数矩阵与增广矩阵为

$$
A = \begin{pmatrix}
1 & 1 & k \\
1 & k & 1 \\
k & 1 & 1
\end{pmatrix},\quad
(A \mid b) = \left(\begin{array}{ccc|c}
1 & 1 & k & 1 \\
1 & k & 1 & 1 \\
k & 1 & 1 & 1
\end{array}\right).
$$

计算行列式（例如按第一行展开）：

$$
\det A = 1 \cdot (k - 1) - 1 \cdot (1 - k) + k \cdot (1 - k^2)
= -(k - 1)^2 (k + 2).
$$

**情形一：$k \neq 1$ 且 $k \neq -2$。** 此时 $\det A \neq 0$，$\operatorname{rank}(A) = 3 = \operatorname{rank}(A \mid b)$，方程组有唯一解。

求这个解。把三个方程相加：

$$
(k + 2)(x_1 + x_2 + x_3) = 3
\quad\Longrightarrow\quad
x_1 + x_2 + x_3 = \frac{3}{k + 2}.
$$

用第一个方程减去上式左边与 $x_1 + x_2 + x_3$ 的差：

$$
x_1 + x_2 + kx_3 - (x_1 + x_2 + x_3) = 1 - \frac{3}{k + 2},
$$

即 $(k - 1)x_3 = \dfrac{k - 1}{k + 2}$，故 $x_3 = \dfrac{1}{k + 2}$。由对称性同理得
$$
x_1 = x_2 = x_3 = \frac{1}{k + 2}.
$$
**情形二：$k = 1$。** 三个方程都变成 $x_1 + x_2 + x_3 = 1$，于是
$$
\operatorname{rank}(A) = 1 = \operatorname{rank}(A \mid b) < 3,
$$
方程组有无穷多解，自由参数个数为 $3 - 1 = 2$。通解为
$$
(x_1, x_2, x_3) = (1 - s - t,\ s,\ t), \quad s, t \in \mathbb{R},
$$
其中特解取 $(1, 0, 0)$，齐次基础解系可取 $(-1, 1, 0)$、$(-1, 0, 1)$。

**情形三：$k = -2$。** 把三行相加，左端为
$$
(-2 + 1 + 1)x_1 + (1 - 2 + 1)x_2 + (1 + 1 - 2)x_3 = 0,
$$
而右端为 $1 + 1 + 1 = 3$，得到矛盾 $0 = 3$。因此 $\operatorname{rank}(A \mid b) = \operatorname{rank}(A) + 1$，方程组无解。

综上：$k \neq 1, -2$ 时有唯一解 $x = \left(\frac{1}{k+2}, \frac{1}{k+2}, \frac{1}{k+2}\right)$；$k = 1$ 时有无穷多解 $(1 - s - t, s, t)$；$k = -2$ 时无解。$\blacksquare$

## 关键技巧

- **方阵先算行列式**：方阵方程组唯一解等价于 $\det A \neq 0$，先解出 $\det A = 0$ 的参数值，可以把讨论范围缩小到有限个特殊值。
- **特殊值代回原矩阵**：不要试图把参数留在秩的比较里做一般性推理，直接代入具体数字比较两个秩最稳妥。
- **利用对称性求和**：本题三个方程相加后交叉项抵消，快速得到 $x_1 + x_2 + x_3$，避免繁琐的消元。
- **行列式因式分解要完整**：$\det A = -(k-1)^2(k+2)$ 中重根 $k=1$ 与单根 $k=-2$ 对应不同的秩行为，必须分别讨论。

## 变式

- **变式 1**：把右端项改为 $(1, 2, 3)^{\mathrm{T}}$，重新讨论 $k$。提示：加和技巧仍然可用。
- **变式 2**：讨论方程组

$$
\begin{cases}
\lambda x + y + z = 1, \\
x + \lambda y + z = \lambda, \\
x + y + \lambda z = \lambda^2
\end{cases}
$$
的解的情况（见 [[ALG-PROB-011]]）。

- **变式 3**：把系数矩阵换成 $A = \begin{pmatrix} 1 & 1 & k \\ 1 & k & 1 \\ k & 1 & 1 \end{pmatrix}$ 但只讨论 $k$ 为整数时的解，说明为何分类结果不依赖数域。
- **变式 4**：若把方程组改为齐次方程组 $A x = 0$，讨论 $k$ 取何值时有非零解，并用 [[ALG-THM-024]] 核对。

## 链接

- 演示定理：[[ALG-THM-027]] 相容性判定、[[ALG-THM-026]] 非齐次解的结构
- 前置概念：[[ALG-DEF-020]] 矩阵的秩、[[ALG-DEF-021]] 线性方程组与解集
- 相关练习：[[ALG-PROB-011]] 含参数方程组分类讨论
