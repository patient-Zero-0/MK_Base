---
title: "Cayley–Hamilton 定理"
type: theorem
id: ALG-THM-041
subject: algebra
chapter: 05-linear-maps
tags:
  - Cayley-Hamilton
  - 特征多项式
  - 矩阵幂
depends:
  - ALG-DEF-036
  - ALG-DEF-015
  - ALG-THM-015
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.5"
difficulty: 4
related:
  - ALG-THM-042
  - ALG-DEF-039
  - ALG-EX-017
  - ALG-EX-018
corollaries:
  - ALG-THM-042
applications:
  - "控制理论：把矩阵高次幂化为低次组合，用于状态方程与能控性矩阵的计算"
  - "数值线性代数：矩阵函数降次为低于 n 次的多项式组合"
---

## 条件

设 $A$ 是域 $F$ 上的 $n$ 阶方阵，其特征多项式为
$$
\chi_A(\lambda) = \det(\lambda I - A) = \lambda^n + c_{n-1}\lambda^{n-1} + \cdots + c_1 \lambda + c_0,
$$
见 [[ALG-DEF-036]]。这里 $F$ 不必是代数闭域。

## 结论

$$
\chi_A(A) = A^n + c_{n-1}A^{n-1} + \cdots + c_1 A + c_0 I = 0,
$$
即 $A$ 零化自己的特征多项式。由此，任意 $k \ge n$ 时 $A^k$ 可表示为 $I, A, \ldots, A^{n-1}$ 的线性组合；对任意多项式 $f$，$f(A)$ 可降次到低于 $n$ 次。进一步，最小多项式整除特征多项式（[[ALG-THM-042]]）。

## 几何/直觉理解

特征多项式记录了变换的全部伸缩率，而矩阵由特征值及特征向量结构决定，所以“把矩阵代入自己的特征多项式得零”并不意外。对可对角化矩阵很容易验证：对角元的每个特征值 $\lambda_i$ 都满足 $\chi_A(\lambda_i) = 0$，故 $\chi_A(A)$ 在每个特征向量上为零。一般矩阵的特征向量可能不足以组成基，需要用多项式矩阵的系数比较来补足，这正是定理证明的深度所在。C-H 提供的零化多项式未必次数最低：$I_2$ 的 $\chi = (\lambda - 1)^2$，而最小多项式是 $\lambda - 1$（[[ALG-THM-042]]）。

## 证明

**证明：** 记 $B(\lambda) = \operatorname{adj}(\lambda I - A)$（[[ALG-DEF-015]]）。由伴随矩阵的基本关系，
$$
B(\lambda)(\lambda I - A) = \det(\lambda I - A) I = \chi_A(\lambda) I.
$$
$B(\lambda)$ 的元素是 $\lambda I - A$ 的 $n - 1$ 阶代数余子式，故是次数不超过 $n - 1$ 的多项式。按 $\lambda$ 的幂展开：
$$
B(\lambda) = B_0 + \lambda B_1 + \cdots + \lambda^{n-1} B_{n-1}, \qquad B_j \in F^{n \times n}.
$$
比较 $B(\lambda)(\lambda I - A) = \chi_A(\lambda) I$ 两边 $\lambda$ 各次幂的矩阵系数，得
$$
-B_0 A = c_0 I, \qquad B_{j-1} - B_j A = c_j I \ (1 \le j \le n-1), \qquad B_{n-1} = I.
$$
把第 $j$ 个等式（$1 \le j \le n-1$）右乘 $A^j$ 并对 $j$ 求和，左端首尾相消得 $B_0 A - B_{n-1}A^n = B_0 A - A^n$，右端为 $\sum_{j=1}^{n-1} c_j A^j$。再与 $-B_0 A = c_0 I$ 相加，得
$$
-A^n = c_0 I + c_1 A + \cdots + c_{n-1} A^{n-1},
$$
移项即 $\chi_A(A) = 0$。$\blacksquare$

## 常见错误

- ✗ 把 $\chi_A(A)$ 理解为“把 $\lambda$ 换成 $A$ 后取行列式”，即 $\det(AI - A) = 0$。这是循环论证；正确做法是把特征多项式的系数作用在矩阵上（见证明）。
- ✗ 认为 C-H 给出次数最低的零化多项式。反例：$I_2$ 的 $\chi = (\lambda - 1)^2$，但 $\lambda - 1$ 已经零化 $I_2$，最小多项式次数更低（[[ALG-THM-042]]）。
- ✗ 对奇异矩阵套用 C-H 求逆公式。反例：$A = \operatorname{diag}(1, 0)$ 的 $\chi = \lambda^2 - \lambda$，$c_0 = 0$，求逆公式中除以 $c_0$ 失效，而 $A$ 确实不可逆。

## 推论与应用

- 降幂计算：$A^k$（$k \ge n$）可用 $I, A, \ldots, A^{n-1}$ 表示，从而 $f(A)$ 只需计算到 $n - 1$ 次（[[ALG-EX-017]]）。
- 逆矩阵公式：当 $\det A = (-1)^n c_0 \neq 0$ 时，$A^{-1} = -\frac{1}{c_0}\left(A^{n-1} + c_{n-1}A^{n-2} + \cdots + c_1 I\right)$。
- 最小多项式整除特征多项式（[[ALG-THM-042]]）；Jordan 标准形的理论也建立在 C-H 之上（[[ALG-THM-043]]）。
- 递推数列的矩阵解法常用 C-H 降阶（[[ALG-EX-018]]）。

## 链接

- 前置：[[ALG-DEF-036]] 特征多项式、[[ALG-DEF-015]] 伴随矩阵、[[ALG-THM-015]] 行列式乘法
- 后续：[[ALG-THM-042]] 最小多项式、[[ALG-THM-043]] Jordan 标准形
- 相关：[[ALG-DEF-039]] 最小多项式与 Jordan 标准形、[[ALG-EX-017]]、[[ALG-EX-018]]

## 跨专业应用

- **控制理论**：计算状态方程中的 $A^k$ 或多项式 $f(A)$ 时，C-H 把高次幂化为低次组合，用于能控性矩阵与状态转移矩阵的计算。
- **数值线性代数**：计算矩阵函数 $f(A)$（如矩阵指数）时，用 C-H 或最小多项式把 $f(A)$ 表示为次数低于 $n$ 的多项式，只需在特征值处匹配。
- **离散动力系统**：线性递推 $x_{k+1} = A x_k$ 满足由 C-H 给出的降阶递推关系，是求通项的基础。
