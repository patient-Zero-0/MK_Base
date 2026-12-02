---
title: "秩与线性相关性综合"
type: problem
id: ALG-PROB-009
subject: algebra
chapter: 03-linear-equations
tags:
  - 秩
  - 线性相关
  - 向量组
depends:
  - ALG-DEF-018
  - ALG-DEF-019
  - ALG-THM-020
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3 习题"
difficulty: 3
tests:
  - ALG-DEF-018
  - ALG-THM-020
  - ALG-THM-022
related:
  - ALG-EX-032
---

## 题目

1. 设 $\alpha_1, \alpha_2, \alpha_3$ 线性无关。证明

$$
\beta_1 = \alpha_1 + \alpha_2,\quad \beta_2 = \alpha_2 + \alpha_3,\quad \beta_3 = \alpha_3 + \alpha_1
$$
也线性无关。
2. 若把第 1 问的条件改为 $\alpha_1, \alpha_2, \alpha_3$ 线性相关，结论“$\beta_1, \beta_2, \beta_3$ 线性无关”是否仍成立？若不成立，举出反例；若可能成立，举例说明。
3. 设 $\alpha_1, \alpha_2, \alpha_3$ 线性无关，判断向量组
$$
\alpha_1 + \alpha_2,\quad \alpha_2 + \alpha_3,\quad \alpha_3 + \alpha_1,\quad \alpha_1 + \alpha_2 + \alpha_3
$$
的线性相关性，并求其秩。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：设 $k_1 \beta_1 + k_2 \beta_2 + k_3 \beta_3 = 0$，按 $\alpha_1, \alpha_2, \alpha_3$ 整理，利用它们线性无关得到关于 $k_1, k_2, k_3$ 的齐次方程组，证明只有零解。
- 第 2 问：若 $\alpha_1 = \alpha_2 = \alpha_3$，看看 $\beta_i$ 之间有什么关系；也可以从“变换 $\beta = N \alpha$ 是可逆线性变换”的角度理解。
- 第 3 问：四个向量都在 $\mathbb{R}^3$ 中，先由 [[ALG-THM-020]] 判定相关；再观察第四个向量与 $\beta_1, \beta_2, \beta_3$ 的关系，确定秩。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**(1)** 设 $k_1 \beta_1 + k_2 \beta_2 + k_3 \beta_3 = 0$，即
$$
k_1(\alpha_1 + \alpha_2) + k_2(\alpha_2 + \alpha_3) + k_3(\alpha_3 + \alpha_1) = 0.
$$
按 $\alpha_i$ 整理：
$$
(k_1 + k_3)\alpha_1 + (k_1 + k_2)\alpha_2 + (k_2 + k_3)\alpha_3 = 0.
$$
由 $\alpha_1, \alpha_2, \alpha_3$ 线性无关，得
$$
k_1 + k_3 = 0,\quad k_1 + k_2 = 0,\quad k_2 + k_3 = 0.
$$
由前两式得 $k_3 = -k_1$、$k_2 = -k_1$，代入第三式得 $-2k_1 = 0$，故 $k_1 = k_2 = k_3 = 0$。因此 $\beta_1, \beta_2, \beta_3$ 线性无关。

**(2)** 结论不成立。反例：取
$$
\alpha_1 = \alpha_2 = \alpha_3 = (1, 0, 0)^{\mathrm{T}},
$$
它们显然线性相关；此时
$$
\beta_1 = (2,0,0)^{\mathrm{T}},\quad \beta_2 = (2,0,0)^{\mathrm{T}},\quad \beta_3 = (2,0,0)^{\mathrm{T}},
$$
三个向量相等，线性相关。事实上，$\beta$ 组与 $\alpha$ 组通过可逆线性变换
$$
(\beta_1, \beta_2, \beta_3) = (\alpha_1, \alpha_2, \alpha_3) N,\quad
N = \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix},\quad \det N = 2 \neq 0
$$
相联系，可逆变换保持线性相关性：$\alpha$ 组相关时 $\beta$ 组必相关，所以结论始终不成立。

**(3)** 由第 1 问，$\beta_1, \beta_2, \beta_3$ 线性无关。又
$$
\alpha_1 + \alpha_2 + \alpha_3 = \frac{1}{2}\big[(\alpha_1 + \alpha_2) + (\alpha_2 + \alpha_3) + (\alpha_3 + \alpha_1)\big] = \frac{1}{2}(\beta_1 + \beta_2 + \beta_3),
$$
故第四个向量可由前三个线性表示。于是该向量组线性相关，且秩为 $3$（由前三个向量无关可知秩至少为 $3$，而四个向量在三维空间中秩至多为 $3$）。$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-018]]：线性无关的定义与“零组合系数全为零”的用法。
- [[ALG-THM-020]]：向量个数超过维数时必相关，用于第 3 问的快速判定。
- [[ALG-THM-022]]：向量组的秩不超过其张成空间的维数，帮助确定第 3 问的秩。
- 构造反例的能力：条件减弱后结论可能失效，应通过具体数值向量验证。
