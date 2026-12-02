---
title: "线性变换与对角化综合"
type: problem
id: ALG-PROB-025
subject: algebra
chapter: 05-linear-maps
tags:
  - 对角化
  - Cayley-Hamilton
  - 矩阵幂
  - 秩-零化度
depends:
  - ALG-DEF-035
  - ALG-DEF-038
  - ALG-THM-037
  - ALG-THM-040
  - ALG-THM-041
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4、§5.5 习题"
difficulty: 4
tests:
  - ALG-THM-040
  - ALG-THM-041
  - ALG-THM-037
related:
  - ALG-EX-016
  - ALG-EX-017
  - ALG-EX-039
---

## 题目

设线性变换 $\varphi: \mathbb{R}^3 \to \mathbb{R}^3$ 在标准基下的矩阵为
$$
A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}.
$$

1. 求 $A$ 的特征多项式与特征值；判断 $\varphi$ 是否可对角化，若可，求可逆矩阵 $P$ 与对角矩阵 $D$ 使 $P^{-1} A P = D$；
2. 利用对角化求 $A^n$（$n$ 为正整数），并用 $n = 2$ 验证公式；
3. 验证 $A$ 满足 Cayley–Hamilton 定理，并用秩-零化度定理解释 $\operatorname{rank}(A - 2I) = 1$。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：按第一行展开特征多项式；重特征值 $\lambda = 2$ 的几何重数为 $3 - \operatorname{rank}(A - 2I)$，与代数重数比较。
- 第 2 问：对角化后 $A = P D P^{-1}$，于是 $A^n = P D^n P^{-1}$；对角矩阵的幂只需逐元取幂。
- 第 3 问：直接计算 $\chi_A(A)$；秩-零化度定理给出 $\operatorname{rank}(A - 2I) + \dim \ker(A - 2I) = 3$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 特征多项式
$$
\chi_A(\lambda) = \det(\lambda I - A) = (\lambda - 1)(\lambda - 2)^2,
$$
特征值为 $1$（代数重数 $1$）与 $2$（代数重数 $2$）。
$$
A - 2I = \begin{pmatrix} -1 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}
$$
的秩为 $1$，故 $\dim \ker(A - 2I) = 2$，等于代数重数。由 [[ALG-THM-040]]，$\varphi$ 可对角化。

对 $\lambda = 1$ 取 $v_1 = (1,0,0)^{\top}$；对 $\lambda = 2$ 解 $(A - 2I)x = 0$，即 $x_1 = x_2$，取
$$
v_2 = (1,1,0)^{\top}, \quad v_3 = (0,0,1)^{\top}.
$$
于是
$$
P = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad
D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \quad P^{-1} A P = D.
$$

**第 2 问。** 由 $P^{-1} = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ 与 $A^n = P D^n P^{-1}$，得
$$
A^n = \begin{pmatrix} 1 & 2^n - 1 & 0 \\ 0 & 2^n & 0 \\ 0 & 0 & 2^n \end{pmatrix}.
$$
取 $n = 2$：$\begin{pmatrix} 1 & 3 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 4 \end{pmatrix} = A^2$，公式成立。

**第 3 问。** 由第 1 问 $\chi_A(\lambda) = \lambda^3 - 5\lambda^2 + 8\lambda - 4$。计算
$$
A^2 = \begin{pmatrix} 1 & 3 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 4 \end{pmatrix}, \quad
A^3 = \begin{pmatrix} 1 & 7 & 0 \\ 0 & 8 & 0 \\ 0 & 0 & 8 \end{pmatrix},
$$
故
$$
A^3 - 5A^2 + 8A - 4I = 0,
$$
这正是 Cayley–Hamilton 定理 [[ALG-THM-041]] 的结论。

秩-零化度定理给出
$$
\operatorname{rank}(A - 2I) + \dim \ker(A - 2I) = 3.
$$
由第 1 问 $\dim \ker(A - 2I) = 2$，故 $\operatorname{rank}(A - 2I) = 1$；反之，秩为 $1$ 说明几何重数为 $2$，与代数重数相等，因此可对角化。两种计算互相印证。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-040]] 可对角化充要条件（几何重数等于代数重数）
- [[ALG-THM-041]] Cayley–Hamilton 定理
- [[ALG-THM-037]] 秩-零化度定理连接秩与零化度
- 对角化求矩阵幂
- 重特征值的处理

## 链接

- 前置：[[ALG-DEF-035]] 特征值与特征向量、[[ALG-DEF-038]] 可对角化
- 核心定理：[[ALG-THM-040]] 可对角化充要条件、[[ALG-THM-041]] Cayley–Hamilton 定理、[[ALG-THM-037]] 秩-零化度定理
- 相关例题：[[ALG-EX-016]] 特征值与对角化、[[ALG-EX-017]] Cayley–Hamilton 求矩阵幂
- 相关例题：[[ALG-EX-039]] 特征值与最小多项式
