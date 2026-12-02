---
title: "Cramer 法则综合应用"
type: problem
id: ALG-PROB-007
subject: algebra
chapter: 02-determinants
tags:
  - Cramer法则
  - 线性方程组
  - 多项式插值
depends:
  - ALG-THM-016
  - ALG-THM-012
  - ALG-THM-013
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4 习题"
difficulty: 4
tests:
  - ALG-THM-016
  - ALG-THM-013
related:
  - ALG-EX-006
---

## 题目

（1）当 $k$ 取何值时，方程组
$$
\begin{cases}
kx + y + z = 1, \\
x + ky + z = k, \\
x + y + kz = k^2
\end{cases}
$$
有唯一解？在有唯一解时求出该解。

（2）求不超过 $2$ 次的多项式 $p(x)$，使 $p(1) = 2$，$p(2) = 3$，$p(3) = 6$。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：系数行列式 $\det A = (k-1)^2(k+2)$，由 [[ALG-THM-016]]，唯一解当且仅当 $k \neq 1$ 且 $k \neq -2$。求 $x, y, z$ 时可把三个方程相加，先得到 $x + y + z$。
- 第 2 问：设 $p(x) = a_0 + a_1x + a_2x^2$，代入三点得 Vandermonde 方程组（[[ALG-THM-013]]），可用 Cramer 法则求系数。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**第 1 问。** 各行和相同，把各列加到第 $1$ 列并倍加化简（[[ALG-THM-012]]），得
$$
\det A = (k+2)(k-1)^2.
$$
由 [[ALG-THM-016]]，$k \neq 1$ 且 $k \neq -2$ 时方程组有唯一解。三式相加得
$$
(k+2)(x+y+z) = k^2 + k + 1,\qquad x+y+z = \frac{k^2+k+1}{k+2}.
$$
用三个方程分别减去 $x+y+z$ 的对应值，得
$$
x = -\frac{k+1}{k+2},\qquad y = \frac{1}{k+2},\qquad z = \frac{(k+1)^2}{k+2}.
$$

**第 2 问。** 设 $p(x) = a_0 + a_1x + a_2x^2$，代入三点得
$$
a_0 + a_1 + a_2 = 2,\quad a_0 + 2a_1 + 4a_2 = 3,\quad a_0 + 3a_1 + 9a_2 = 6.
$$
系数行列式 $V = (2-1)(3-1)(3-2) = 2 \neq 0$。由 Cramer 法则，
$$
\det A_0 = 6,\quad \det A_1 = -4,\quad \det A_2 = 2,
$$
故 $a_0 = 3$、$a_1 = -2$、$a_2 = 1$，即 $p(x) = x^2 - 2x + 3$，检验三点均成立。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-016]]：Cramer 法则的条件与结论
- 含参数方程组的唯一解判据
- [[ALG-THM-013]]：Vandermonde 行列式非零保证插值唯一
- 对称方程组整体求和的化简技巧

## 链接

- 前置：[[ALG-THM-016]]、[[ALG-THM-012]]
- 例题：[[ALG-EX-006]] 用 Cramer 法则解三元线性方程组
- 相关：[[ALG-THM-013]] Vandermonde 行列式、[[ALG-EX-005]] 广义 Vandermonde 型行列式
