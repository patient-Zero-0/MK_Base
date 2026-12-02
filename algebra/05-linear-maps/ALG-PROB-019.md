---
title: "最小多项式 / Cayley–Hamilton 综合"
type: problem
id: ALG-PROB-019
subject: algebra
chapter: 05-linear-maps
tags:
  - 最小多项式
  - Cayley-Hamilton
  - 幂等矩阵
  - 对角化
depends:
  - ALG-DEF-039
  - ALG-THM-040
  - ALG-THM-041
  - ALG-THM-042
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.5 习题"
difficulty: 4
tests:
  - ALG-THM-042
  - ALG-THM-041
  - ALG-THM-040
related:
  - ALG-EX-039
  - ALG-PROB-018
---

## 题目

1. 设 $A$ 是 $n$ 阶矩阵且 $A^2 = A$。求 $A$ 的特征值的可能取值，并证明 $A$ 可对角化；
2. 设 $A^3 = I$ 且 $A \neq I$。在 $\mathbb{R}$ 上和 $\mathbb{C}$ 上分别求 $A$ 的最小多项式的全部可能形式；
3. 设 $A$ 的最小多项式为 $m_A(\lambda) = \lambda^2 - 3\lambda + 2$，求 $A$ 的全部特征值，并判断 $A$ 是否可对角化。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：由 $A^2 - A = 0$ 知最小多项式整除 $\lambda(\lambda - 1)$，它没有重根。
- 第 2 问：最小多项式整除 $\lambda^3 - 1$，且 $A \neq I$ 排除 $m_A = \lambda - 1$。在 $\mathbb{R}$ 上注意 $\lambda^2 + \lambda + 1$ 不可约；在 $\mathbb{C}$ 上注意最小多项式可能只取部分一次因式，例如 $A = \omega I$。
- 第 3 问：最小多项式的根恰好是特征值，再结合"无重根"判据。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 由 $A^2 = A$ 得 $A(A - I) = 0$，故 $m_A(\lambda)$ 整除 $\lambda(\lambda - 1)$。于是 $m_A$ 的根只能取自 $\{0, 1\}$，特征值只能是 $0$ 或 $1$；两者都可能取到（$A = 0$ 与 $A = I$ 分别是极端例子）。

又 $\lambda(\lambda - 1)$ 无重根，它的因式也无重根，故 $m_A$ 无重根。由 [[ALG-THM-042]]，$A$ 可对角化。

**第 2 问。** 由 $A^3 = I$ 得 $A^3 - I = 0$，故 $m_A$ 整除
$$
\lambda^3 - 1 = (\lambda - 1)(\lambda^2 + \lambda + 1).
$$
且 $A \neq I$ 排除 $m_A = \lambda - 1$。

在 $\mathbb{R}$ 上，$\lambda^2 + \lambda + 1$ 不可约，故 $m_A$ 只能是
$$
\lambda^2 + \lambda + 1 \quad \text{或} \quad \lambda^3 - 1.
$$
两者都能实现：$A = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ 满足 $A^2 + A + I = 0$，故 $A^3 = I$、$A \neq I$，最小多项式为 $\lambda^2 + \lambda + 1$；把它与 $1$ 阶矩阵 $(1)$ 作块对角矩阵 $B = \operatorname{diag}(1, A)$，则 $B^3 = I$、$B \neq I$，且两块的极小多项式互素，故 $m_B = \lambda^3 - 1$。

在 $\mathbb{C}$ 上，$\lambda^3 - 1 = (\lambda - 1)(\lambda - \omega)(\lambda - \omega^2)$，其中 $\omega$ 是三次本原单位根。$m_A$ 是其中若干互异一次因式之积（因为它整除无重根的 $\lambda^3 - 1$）。排除 $\lambda - 1$ 后，全部可能形式为
$$
\lambda - \omega,\quad \lambda - \omega^2,\quad \lambda^2 + \lambda + 1,\quad (\lambda - 1)(\lambda - \omega),\quad (\lambda - 1)(\lambda - \omega^2),\quad \lambda^3 - 1.
$$
这些形式都能用对角矩阵实现，例如 $A = \omega I$ 给出 $m_A = \lambda - \omega$，$A = \operatorname{diag}(1, \omega)$ 给出 $m_A = (\lambda - 1)(\lambda - \omega)$。

**第 3 问。** 把最小多项式分解：$m_A(\lambda) = (\lambda - 1)(\lambda - 2)$。由 [[ALG-THM-042]]，最小多项式的根恰好是特征值，所以 $1$ 与 $2$ 都是 $A$ 的特征值，且 $A$ 没有其他特征值。又 $m_A$ 无重根，由 [[ALG-THM-042]] 的判据，$A$ 可对角化。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-042]] 最小多项式的性质：整除特征多项式、根等于特征值、无重根等价于可对角化
- [[ALG-THM-041]] Cayley–Hamilton 定理提供的零化多项式
- [[ALG-THM-040]] 可对角化与几何重数
- 在 $\mathbb{R}$ 与 $\mathbb{C}$ 上因式分解的差异
- 由最小多项式反推特征值

## 链接

- 前置：[[ALG-DEF-039]] 最小多项式
- 核心定理：[[ALG-THM-042]] 最小多项式及其性质、[[ALG-THM-041]] Cayley–Hamilton 定理
- 相关例题：[[ALG-EX-039]] 特征值与最小多项式
- 相关习题：[[ALG-PROB-018]] 对角化判定与计算
