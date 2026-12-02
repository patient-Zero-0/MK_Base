---
title: "齐次与非齐次方程组的解结构"
type: example
id: ALG-EX-034
subject: algebra
chapter: 03-linear-equations
tags:
  - 线性方程组
  - 解的结构
  - 基础解系
  - 非齐次
depends:
  - ALG-DEF-021
  - ALG-DEF-022
  - ALG-THM-024
  - ALG-THM-025
  - ALG-THM-026
  - ALG-THM-027
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.4 例题"
difficulty: 3
illustrates:
  - ALG-THM-024
  - ALG-THM-026
related:
  - ALG-EX-010
  - ALG-PROB-010
---

## 题目

设
$$
A = \begin{pmatrix}
1 & 2 & -1 & 1 \\
2 & 4 & -2 & 2 \\
0 & 1 & 1 & 3
\end{pmatrix},\quad
b = \begin{pmatrix} 1 \\ 2 \\ 0 \end{pmatrix}.
$$

**(1)** 判断 $A x = 0$ 是否有非零解，并求它的基础解系。

**(2)** 判断 $A x = b$ 是否相容；若相容，求其通解。

**(3)** 验证非齐次解的结构：从通解中取两个不同的解 $x_1, x_2$，验证 $x_1 - x_2$ 是齐次解，而 $x_1 + x_2$ 一般不是 $A x = b$ 的解。

## 分析

先求 $\operatorname{rank}(A)$。观察矩阵：第 $2$ 行是第 $1$ 行的 $2$ 倍，故秩至多为 $2$；第 $1$ 行与第 $3$ 行不成比例，故秩为 $2$。

由 [[ALG-THM-024]]，$\operatorname{rank}(A) = 2 < 4$（未知量个数），故 $A x = 0$ 有非零解；由 [[ALG-THM-025]]，解空间维数为 $4 - 2 = 2$，基础解系应含两个向量。把 $A$ 化为 RREF 后，自由变量取 $x_3, x_4$，轮流取单位值即可构造基础解系。

对非齐次方程组，先比较 $\operatorname{rank}(A)$ 与 $\operatorname{rank}(A \mid b)$（[[ALG-THM-027]]）。注意 $b = (1,2,0)^{\mathrm{T}}$ 恰好是 $A$ 的第 $1$ 列，所以 $x_0 = (1,0,0,0)^{\mathrm{T}}$ 是一个特解；再由 [[ALG-THM-026]]，通解等于这个特解加上齐次通解。

## 解答

**解：**

**(1)** 对 $A$ 作初等行变换：

$$
A = \begin{pmatrix}
1 & 2 & -1 & 1 \\
2 & 4 & -2 & 2 \\
0 & 1 & 1 & 3
\end{pmatrix}
\xrightarrow{r_2 \leftarrow r_2 - 2r_1}
\begin{pmatrix}
1 & 2 & -1 & 1 \\
0 & 0 & 0 & 0 \\
0 & 1 & 1 & 3
\end{pmatrix}
\rightarrow \begin{pmatrix}
1 & 2 & -1 & 1 \\
0 & 1 & 1 & 3 \\
0 & 0 & 0 & 0
\end{pmatrix}.
$$

继续向上消元化为 RREF：

$$
\rightarrow \begin{pmatrix}
1 & 0 & -3 & -5 \\
0 & 1 & 1 & 3 \\
0 & 0 & 0 & 0
\end{pmatrix}.
$$

行秩为 $2$，故 $\operatorname{rank}(A) = 2 < 4 = n$，$A x = 0$ 有非零解（[[ALG-THM-024]]）。主元列为第 $1, 2$ 列，自由变量为 $x_3, x_4$；由 RREF 得
$$
x_1 = 3x_3 + 5x_4, \qquad x_2 = -x_3 - 3x_4.
$$
令 $(x_3, x_4) = (1,0)$、$(0,1)$，得基础解系
$$
\eta_1 = (3, -1, 1, 0)^{\mathrm{T}},\qquad \eta_2 = (5, -3, 0, 1)^{\mathrm{T}}.
$$
通解为 $x = c_1 \eta_1 + c_2 \eta_2$（$c_1, c_2 \in \mathbb{R}$）。

**(2)** 增广矩阵为
$$
(A \mid b) = \left(\begin{array}{cccc|c}
1 & 2 & -1 & 1 & 1 \\
2 & 4 & -2 & 2 & 2 \\
0 & 1 & 1 & 3 & 0
\end{array}\right).
$$
对它作同样的行变换，得
$$
\left(\begin{array}{cccc|c}
1 & 0 & -3 & -5 & 1 \\
0 & 1 & 1 & 3 & 0 \\
0 & 0 & 0 & 0 & 0
\end{array}\right).
$$
故 $\operatorname{rank}(A \mid b) = 2 = \operatorname{rank}(A)$，方程组相容（[[ALG-THM-027]]）。取 $x_3 = x_4 = 0$，由上式得特解
$$
x_0 = (1, 0, 0, 0)^{\mathrm{T}}.
$$
由 [[ALG-THM-026]]，通解为
$$
x = x_0 + c_1 \eta_1 + c_2 \eta_2
= (1, 0, 0, 0)^{\mathrm{T}} + c_1 (3, -1, 1, 0)^{\mathrm{T}} + c_2 (5, -3, 0, 1)^{\mathrm{T}},
\quad c_1, c_2 \in \mathbb{R}.
$$
也可写成 $(x_1, x_2, x_3, x_4) = (1 + 3c_1 + 5c_2,\ -c_1 - 3c_2,\ c_1,\ c_2)$。

**(3)** 取 $c_1 = 1, c_2 = 0$ 得 $x_1 = (4, -1, 1, 0)^{\mathrm{T}}$；取 $c_1 = 0, c_2 = 1$ 得 $x_2 = (6, -3, 0, 1)^{\mathrm{T}}$。两者都是 $A x = b$ 的解。

差：
$$
x_1 - x_2 = (-2, 2, 1, -1)^{\mathrm{T}} = -\eta_1 + \eta_2,
$$
它是齐次解，直接验证 $A(x_1 - x_2) = b - b = 0$。

和：
$$
A(x_1 + x_2) = A x_1 + A x_2 = b + b = 2b \neq b \quad (b \neq 0),
$$
故 $x_1 + x_2$ 不是 $A x = b$ 的解。这与 [[ALG-THM-026]] 的结论一致：非齐次解集对“差”封闭（差为齐次解），对“和”不封闭。$\blacksquare$

## 关键技巧

- **秩先于一切**：先算 $\operatorname{rank}(A)$，就能同时判断齐次解空间维数（$n - r$）与非齐次方程组是否相容（比较增广矩阵的秩）。
- **特解“看”出来**：当 $b$ 恰为 $A$ 的某一列时，对应的单位向量就是特解，不必重新解方程。
- **通解 = 特解 + 齐次通解**：先求齐次基础解系，再补一个特解，两部分不要混淆。
- **验证结构性质**：两解之差为齐次解、系数和为 $1$ 的仿射组合仍是解，这两个性质是检验通解是否写对的好方法。

## 变式

- **变式 1**：把 $b$ 改为 $(1, 3, 0)^{\mathrm{T}}$，判断方程组是否相容，并说明理由。
- **变式 2**：把 $b$ 改为 $(2, 4, 0)^{\mathrm{T}}$，求通解，并指出此时 $x_0 = (2,0,0,0)^{\mathrm{T}}$ 也是一个特解。
- **变式 3**：证明：若 $x_1, x_2, x_3$ 都是 $A x = b$ 的解，则 $\frac{1}{3}(x_1 + x_2 + x_3)$ 也是解。
- **变式 4**：设 $A$ 为 $3 \times 4$ 矩阵且 $\operatorname{rank}(A) = 2$，若 $A x = b$ 有两个不同的解，问 $A x = b$ 有多少个解？说明理由。

## 链接

- 演示定理：[[ALG-THM-024]] 齐次方程组有非零解的充要条件、[[ALG-THM-026]] 非齐次解的结构
- 支撑定理：[[ALG-THM-025]] 齐次解空间维数、[[ALG-THM-027]] 相容性判定
- 前置概念：[[ALG-DEF-021]] 齐次 / 非齐次方程组与解集、[[ALG-DEF-022]] 基础解系
- 相关例题：[[ALG-EX-010]] 求齐次方程组的基础解系、[[ALG-EX-011]] 含参数方程组的讨论
