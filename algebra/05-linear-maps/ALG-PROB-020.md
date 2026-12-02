---
title: "Jordan 标准形 / 谱定理综合"
type: problem
id: ALG-PROB-020
subject: algebra
chapter: 05-linear-maps
tags:
  - Jordan 标准形
  - 谱定理
  - 正交对角化
  - 正定矩阵
depends:
  - ALG-DEF-039
  - ALG-THM-040
  - ALG-THM-042
  - ALG-THM-043
  - ALG-THM-044
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4、§5.6 习题"
difficulty: 5
tests:
  - ALG-THM-043
  - ALG-THM-044
  - ALG-THM-042
related:
  - ALG-EX-040
  - ALG-PROB-019
---

## 题目

1. 求 $A = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 3 \end{pmatrix}$ 的 Jordan 标准形与最小多项式，并求可逆矩阵 $P$ 使 $P^{-1} A P$ 为 Jordan 标准形；
2. 设 $B = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$，求正交矩阵 $Q$ 使 $Q^{\top} B Q$ 为对角矩阵；
3. 设 $C$ 是实对称矩阵且所有特征值都大于 $0$。用谱定理证明：对任意非零向量 $x$ 有 $x^{\top} C x > 0$。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：$\lambda = 2$ 的几何重数等于 $\dim \ker(A - 2I)$，它决定 Jordan 块的个数；块的总大小等于代数重数。求 $P$ 需要广义特征向量链 $v, w$，满足 $(A - 2I)w = v$。
- 第 2 问：先求特征值与特征向量，再单位化；不同特征值的特征向量自动正交。
- 第 3 问：由谱定理写 $C = Q D Q^{\top}$，令 $y = Q^{\top} x$，则 $x^{\top} C x = \sum \lambda_i y_i^2$。注意 $x \neq 0$ 时 $y \neq 0$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 特征多项式
$$
\chi_A(\lambda) = (\lambda - 2)^2(\lambda - 3).
$$
$A - 2I = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 1 \end{pmatrix}$ 的秩为 $2$，故 $\dim \ker(A - 2I) = 1$。于是 $\lambda = 2$ 只有一个 Jordan 块，大小为 $2$；$\lambda = 3$ 对应一个 $1$ 阶块。因此
$$
J = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}, \quad m_A(\lambda) = (\lambda - 2)^2(\lambda - 3).
$$
最小多项式的指数由最大块的阶数确定，且 $(A - 2I)^2(A - 3I) = 0$ 而 $(A - 2I)(A - 3I) \neq 0$。

求链：$v = (1,0,0)^{\top}$ 满足 $(A - 2I)v = 0$；解 $(A - 2I)w = v$ 得 $w = (0,1,0)^{\top}$；$u = (1,1,1)^{\top}$ 满足 $(A - 3I)u = 0$。取
$$
P = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix},
$$
直接计算得 $P^{-1} A P = J$。

**第 2 问。** $\chi_B(\lambda) = (\lambda - 1)^2 - 4 = (\lambda - 3)(\lambda + 1)$。对 $\lambda = 3$ 取特征向量 $(1,1)^{\top}$，对 $\lambda = -1$ 取 $(1,-1)^{\top}$，单位化后得
$$
Q = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \quad
Q^{\top} B Q = \begin{pmatrix} 3 & 0 \\ 0 & -1 \end{pmatrix}, \quad Q^{\top} Q = I.
$$

**第 3 问。** 由谱定理 [[ALG-THM-044]]，存在正交矩阵 $Q$ 与实对角矩阵 $D = \operatorname{diag}(\lambda_1, \ldots, \lambda_n)$，使 $C = Q D Q^{\top}$，其中 $\lambda_i > 0$。对 $x \neq 0$，令 $y = Q^{\top} x$。由 $Q$ 可逆知 $y \neq 0$，于是
$$
x^{\top} C x = x^{\top} Q D Q^{\top} x = y^{\top} D y = \sum_{i=1}^{n} \lambda_i y_i^2 > 0.
$$
故 $C$ 正定。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-043]] Jordan 标准形的存在唯一与块结构
- [[ALG-THM-044]] 实对称矩阵的正交对角化（谱定理）
- [[ALG-THM-042]] 最小多项式与 Jordan 块大小的关系
- 广义特征向量链的构造
- 正定性的谱刻画

## 链接

- 前置：[[ALG-DEF-039]] 最小多项式与 Jordan 标准形、[[ALG-THM-040]] 可对角化充要条件
- 核心定理：[[ALG-THM-043]] Jordan 标准形、[[ALG-THM-044]] 谱定理
- 相关例题：[[ALG-EX-040]] Jordan 标准形与实对称矩阵正交对角化
- 相关习题：[[ALG-PROB-019]] 最小多项式与 Cayley–Hamilton 综合
