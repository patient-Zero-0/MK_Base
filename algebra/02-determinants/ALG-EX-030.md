---
title: "初等变换与加边法计算行列式"
type: example
id: ALG-EX-030
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 加边法
  - 初等变换
  - 秩一更新
depends:
  - ALG-THM-010
  - ALG-THM-012
  - ALG-THM-018
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2"
difficulty: 3
illustrates:
  - ALG-THM-012
  - ALG-THM-018
related:
  - ALG-EX-004
  - ALG-PROB-022
corollaries: []
applications: []
---

## 题目

计算 $n$ 阶行列式
$$
D_n = \det\begin{pmatrix}
x_1 + 1 & 1 & \cdots & 1 \\
1 & x_2 + 1 & \cdots & 1 \\
\vdots & \vdots & \ddots & \vdots \\
1 & 1 & \cdots & x_n + 1
\end{pmatrix},
$$
其中 $x_1x_2\cdots x_n \neq 0$；并求出 $x_i = i$（$1 \leq i \leq n$）、$n = 3$ 时的值。

## 分析

非对角元全为 $1$，说明 $D_n$ 是"对角矩阵加秩一矩阵"：取 $A = \operatorname{diag}(x_1, \ldots, x_n)$，$u = v = (1, 1, \ldots, 1)^{\top}$，则 $D_n = \det(A + uv^{\top})$。直接展开会产生大量重复项，应当利用 [[ALG-THM-018]] 的加边恒等式，把 $n$ 阶行列式嵌入一个 $n+1$ 阶分块矩阵。加边后新增的首行、首列恰好记录秩一更新的两个方向，再用倍加列变换（[[ALG-THM-012]]）把第一列消成只剩首元，按第一列展开就化为对角矩阵的行列式。

关键观察：加边矩阵的每行只有一个 $-1$ 和一个 $x_i$，所以用第 $i+1$ 列的 $1/x_i$ 倍就能消去第一列中的 $-1$。条件 $x_i \neq 0$ 保证除法可行。

## 解答

**解：** 记 $A = \operatorname{diag}(x_1, \ldots, x_n)$，$u = v = (1, 1, \ldots, 1)^{\top}$，则 $D_n = \det(A + uv^{\top})$。由 [[ALG-THM-018]] 的加边恒等式，
$$
D_n = \det M, \qquad
M = \begin{pmatrix}
1 & 1 & \cdots & 1 \\
-1 & x_1 & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
-1 & 0 & \cdots & x_n
\end{pmatrix},
$$
其中 $M$ 是 $n+1$ 阶矩阵。对 $i = 1, \ldots, n$，把 $M$ 的第 $i+1$ 列乘以 $\dfrac{1}{x_i}$ 加到第 $1$ 列。由 [[ALG-THM-012]]，倍加列变换不改变行列式，故
$$
\det M = \det\begin{pmatrix}
1 + \sum\limits_{i=1}^{n}\dfrac{1}{x_i} & 1 & \cdots & 1 \\
0 & x_1 & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & x_n
\end{pmatrix}.
$$
按第 $1$ 列展开，得
$$
D_n = \left(1 + \sum_{i=1}^{n}\frac{1}{x_i}\right)\prod_{i=1}^{n}x_i = \prod_{i=1}^{n}x_i + \sum_{i=1}^{n}\prod_{j \neq i}x_j.
$$

当 $x_i = i$ 时，$D_n = n!\,(1 + H_n)$，其中 $H_n = 1 + \dfrac{1}{2} + \cdots + \dfrac{1}{n}$。取 $n = 3$：
$$
D_3 = 6\left(1 + 1 + \frac{1}{2} + \frac{1}{3}\right) = 17.
$$
直接计算 $n = 3$ 的矩阵 $\begin{pmatrix} 2 & 1 & 1 \\ 1 & 3 & 1 \\ 1 & 1 & 4 \end{pmatrix}$：$2(12-1) - (4-1) + (1-3) = 17$，与公式一致。$\blacksquare$

## 关键技巧

- **识别秩一结构**：非对角元全相同时，矩阵等于对角矩阵加秩一矩阵，是加边法的入口。
- **写对加边方向**：首行为 $[1, v^{\top}]$、首列为 $[1, -u^{\top}]^{\top}$，负号不能丢。
- **加边后用倍加消元**：借助对角元 $x_i$ 把第一列消成只剩首元，倍加列变换不改变行列式。
- **用具体值复算**：取 $x_i = i$、$n = 3$ 直接计算，检验符号与公式。

## 变式

- **变式 1**：若 $x_1 = \cdots = x_n = x \neq 0$，证明 $D_n = x^{n-1}(x+n)$。提示：$\prod x_i \left(1 + \sum 1/x_i\right) = x^n(1 + n/x)$。
- **变式 2**：把非对角元 $1$ 换成 $b$，即求 $\det\big(\operatorname{diag}(x_1, \ldots, x_n) + bJ\big)$，其中 $J$ 是全 $1$ 矩阵。提示：$bJ = u(bv)^{\top}$，结果为 $\prod x_i\left(1 + b\sum 1/x_i\right)$。
- **变式 3**：去掉 $x_i \neq 0$ 的条件，说明上述公式对任意 $x_i$ 仍成立。提示：对含零元的情形直接用初等变换验证。

## 链接

- 演示定理：[[ALG-THM-012]] 初等变换对行列式的影响、[[ALG-THM-018]] 行列式的加边法
- 前置：[[ALG-THM-010]] 行列式基本性质
- 相关例题：[[ALG-EX-004]] 用性质与降阶展开计算具体行列式
- 综合练习：[[ALG-PROB-022]] 行列式计算综合
