---
title: "解的结构证明"
type: problem
id: ALG-PROB-010
subject: algebra
chapter: 03-linear-equations
tags:
  - 线性方程组
  - 解的结构
  - 证明
depends:
  - ALG-DEF-021
  - ALG-THM-025
  - ALG-THM-026
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.4 习题"
difficulty: 4
tests:
  - ALG-THM-025
  - ALG-THM-026
related:
  - ALG-EX-034
  - ALG-PROB-023
---

## 题目

设 $A$ 是 $m \times n$ 矩阵，$b \in \mathbb{R}^m$ 且 $b \neq 0$。设 $A x = b$ 是相容的，$x_1, x_2$ 是它的两个解。

1. 证明 $x_1 - x_2$ 是齐次方程组 $A x = 0$ 的解，并证明 $x_1 + x_2$ 是方程组 $A x = 2b$ 的解。
2. 证明：对任意 $\lambda_1, \lambda_2 \in \mathbb{R}$，$\lambda_1 x_1 + \lambda_2 x_2$ 是 $A x = b$ 的解，当且仅当 $\lambda_1 + \lambda_2 = 1$。
3. 推广：若 $x_1, \ldots, x_s$ 都是 $A x = b$ 的解，证明 $\sum_{i=1}^{s} \lambda_i x_i$ 是 $A x = b$ 的解当且仅当 $\sum_{i=1}^{s}\lambda_i = 1$。
4. 设 $x_0$ 是 $A x = b$ 的一个特解，证明映射 $\varphi: N(A) \to \{x \mid A x = b\}$，$\varphi(\eta) = x_0 + \eta$ 是双射（一一对应）。

## 提示

<details><summary>点击展开提示</summary>

- 前三问都只需代入：$A(\sum \lambda_i x_i) = (\sum \lambda_i) b$，再与 $b$ 比较；注意 $b \neq 0$ 保证“$c b = b$ 推出 $c = 1$”。
- 第 4 问：先验证 $\varphi$ 的像确实落在解集中（[[ALG-THM-026]]），再证单射（$\varphi(\eta_1) = \varphi(\eta_2)$ 推出 $\eta_1 = \eta_2$）与满射（任一解 $x$ 都可写成 $x_0 + (x - x_0)$）。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**(1)** 由 $A x_1 = b$、$A x_2 = b$，得
$$
A(x_1 - x_2) = A x_1 - A x_2 = b - b = 0,
$$
故 $x_1 - x_2$ 是 $A x = 0$ 的解。又
$$
A(x_1 + x_2) = A x_1 + A x_2 = b + b = 2b,
$$
故 $x_1 + x_2$ 是 $A x = 2b$ 的解。

**(2)** 对任意 $\lambda_1, \lambda_2 \in \mathbb{R}$，
$$
A(\lambda_1 x_1 + \lambda_2 x_2) = \lambda_1 A x_1 + \lambda_2 A x_2 = (\lambda_1 + \lambda_2) b.
$$
于是
$$
\lambda_1 x_1 + \lambda_2 x_2 \text{ 是 } A x = b \text{ 的解}
\iff (\lambda_1 + \lambda_2) b = b
\iff (\lambda_1 + \lambda_2 - 1) b = 0.
$$
因为 $b \neq 0$，所以上式等价于 $\lambda_1 + \lambda_2 - 1 = 0$，即 $\lambda_1 + \lambda_2 = 1$。

**(3)** 完全类似：
$$
A\left(\sum_{i=1}^{s} \lambda_i x_i\right) = \sum_{i=1}^{s} \lambda_i A x_i = \left(\sum_{i=1}^{s} \lambda_i\right) b.
$$
它是 $A x = b$ 的解当且仅当 $\left(\sum_i \lambda_i\right) b = b$，由 $b \neq 0$ 得 $\sum_i \lambda_i = 1$。

**(4)** 由 [[ALG-THM-026]]，$A x = b$ 的解集恰为 $x_0 + N(A)$，故 $\varphi$ 的像包含在解集中；反过来，任一解 $x$ 满足 $A(x - x_0) = 0$，即 $x - x_0 \in N(A)$，故 $x = \varphi(x - x_0)$，所以 $\varphi$ 是满射。

再证单射：若 $\varphi(\eta_1) = \varphi(\eta_2)$，即 $x_0 + \eta_1 = x_0 + \eta_2$，两边减去 $x_0$ 得 $\eta_1 = \eta_2$。故 $\varphi$ 是双射。

这说明：非齐次方程组的解集与齐次解空间“形状完全相同”，只是整体平移了 $x_0$；解集的自由参数个数等于 $\dim N(A) = n - \operatorname{rank}(A)$（[[ALG-THM-025]]）。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-026]]：非齐次解集等于“特解加齐次解空间”，本题第 4 问正是这一定理的映射表述。
- [[ALG-THM-025]]：解空间维数公式用于说明解集与 $N(A)$ 的维数一致。
- 仿射组合与线性组合的区别：系数和为 $1$ 的组合仍是解，一般的线性组合不是。
- 证明双射的规范步骤：先验证像、再证满射与单射。
