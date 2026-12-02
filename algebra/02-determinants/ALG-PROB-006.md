---
title: "伴随矩阵与逆矩阵"
type: problem
id: ALG-PROB-006
subject: algebra
chapter: 02-determinants
tags:
  - 伴随矩阵
  - 逆矩阵
depends:
  - ALG-DEF-015
  - ALG-THM-017
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4 习题"
difficulty: 3
tests:
  - ALG-THM-017
  - ALG-DEF-015
related:
  - ALG-THM-015
---

## 题目

设 $A$ 是 $n$ 阶可逆矩阵（$n \geq 2$），$A^*$ 是伴随矩阵。

1. 证明 $(A^*)^{-1} = (A^{-1})^* = \dfrac{1}{\det A}A$。
2. 若 $\operatorname{rank} A = n-1$，证明 $\operatorname{rank} A^* = 1$。
3. 设 $A$ 为 3 阶方阵，$\det A = 2$，求 $\det\big((2A)^{-1} - A^*\big)$。

## 提示

<details><summary>点击展开提示</summary>

- 第 1、3 问都用 $AA^* = (\det A)I$ 与 $\det(A^{-1}) = 1/\det A$（[[ALG-THM-017]]、[[ALG-THM-015]]）。
- 第 2 问：$AA^* = 0$ 给出 $A^*$ 的列属于 $Ax = 0$ 的解空间，维数为 $1$（[[ALG-THM-025]]）；又存在非零的 $(n-1)$ 阶子式，得 $A^* \neq 0$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**第 1 问。** 由 [[ALG-THM-017]]，$AA^* = (\det A)I$；两边取逆得 $(A^*)^{-1}A^{-1} = \dfrac{1}{\det A}I$，故 $(A^*)^{-1} = \dfrac{1}{\det A}A$。又 $A^* = (\det A)A^{-1}$，故 $(A^{-1})^* = \det(A^{-1})(A^{-1})^{-1} = \dfrac{1}{\det A}A$，两者相等。

**第 2 问。** 由 $\det A = 0$ 得 $AA^* = 0$，即 $A^*$ 的每一列都是 $Ax = 0$ 的解；$\operatorname{rank} A = n-1$ 时解空间为 $1$ 维（[[ALG-THM-025]]），故 $\operatorname{rank} A^* \leq 1$。又此时存在非零的 $(n-1)$ 阶子式，故 $A^* \neq 0$，$\operatorname{rank} A^* \geq 1$，于是 $\operatorname{rank} A^* = 1$。

**第 3 问。** $A^* = 2A^{-1}$，且 $(2A)^{-1} = \dfrac{1}{2}A^{-1}$，故
$$
(2A)^{-1} - A^* = -\frac{3}{2}A^{-1},\qquad
\det\big((2A)^{-1} - A^*\big) = \left(-\frac{3}{2}\right)^3\cdot\frac{1}{\det A} = -\frac{27}{16}.
$$
$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-015]]：伴随矩阵的定义
- [[ALG-THM-017]]：$AA^* = (\det A)I$ 与求逆公式
- [[ALG-THM-015]]：乘法定理与 $\det(A^{-1})$
- 伴随矩阵的秩与解空间维数的联系

## 链接

- 前置：[[ALG-DEF-015]]、[[ALG-THM-017]]
- 相关：[[ALG-EX-007]]、[[ALG-PROB-022]]
