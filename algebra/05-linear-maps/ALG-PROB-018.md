---
title: "对角化判定与计算"
type: problem
id: ALG-PROB-018
subject: algebra
chapter: 05-linear-maps
tags:
  - 对角化
  - 特征值
  - 几何重数
depends:
  - ALG-DEF-035
  - ALG-DEF-038
  - ALG-THM-039
  - ALG-THM-040
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4 习题"
difficulty: 4
tests:
  - ALG-THM-040
  - ALG-THM-039
  - ALG-DEF-038
related:
  - ALG-EX-016
  - ALG-EX-039
---

## 题目

判断下列矩阵是否可对角化；若可对角化，求可逆矩阵 $P$ 与对角矩阵 $D$，使 $P^{-1} A P = D$：
$$
A = \begin{pmatrix} 1 & 2 \\ 3 & 2 \end{pmatrix}, \quad
B = \begin{pmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 4 \end{pmatrix}, \quad
C = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}.
$$

## 提示

<details><summary>点击展开提示</summary>

- 先求特征多项式并分解，得到特征值及其代数重数。
- 对有重根的特征值，计算 $\operatorname{rank}(\lambda I - A)$，几何重数为 $n - \operatorname{rank}$；与代数重数比较。
- $A$ 的特征值互异，直接可对角化；$C$ 的秩为 $1$，零特征值的特征子空间维数可直接看出。
- 求 $P$ 时把各特征子空间的基向量按列排列，最后检查 $\det P \neq 0$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**矩阵 A。** 特征多项式
$$
\chi_A(\lambda) = (\lambda - 1)(\lambda - 2) - 6 = \lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1),
$$
特征值 $4, -1$ 互异，由 [[ALG-THM-040]] 知 $A$ 可对角化。

对 $\lambda = 4$，$A - 4I = \begin{pmatrix} -3 & 2 \\ 3 & -2 \end{pmatrix}$，取 $v_1 = (2,3)^{\top}$。

对 $\lambda = -1$，$A + I = \begin{pmatrix} 2 & 2 \\ 3 & 3 \end{pmatrix}$，取 $v_2 = (1,-1)^{\top}$。于是
$$
P = \begin{pmatrix} 2 & 1 \\ 3 & -1 \end{pmatrix}, \quad \det P = -5 \neq 0, \quad
P^{-1} A P = \begin{pmatrix} 4 & 0 \\ 0 & -1 \end{pmatrix}.
$$

**矩阵 B。** 特征多项式 $\chi_B(\lambda) = (\lambda - 3)^2(\lambda - 4)$。对 $\lambda = 3$，
$$
B - 3I = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}
$$
的秩为 $2$，故 $\dim \ker(B - 3I) = 3 - 2 = 1 < 2$。几何重数小于代数重数，由 [[ALG-THM-040]]，$B$ 不可对角化。

**矩阵 C。** 注意 $C = e e^{\top}$，其中 $e = (1,1,1)^{\top}$，秩为 $1$。故特征多项式为 $\chi_C(\lambda) = \lambda^2(\lambda - 3)$，特征值为 $3, 0, 0$。

$\lambda = 0$ 的特征子空间是 $\ker C = \{x \mid x_1 + x_2 + x_3 = 0\}$，维数为 $3 - 1 = 2$，等于代数重数；$\lambda = 3$ 的特征子空间由 $e$ 张成，维数为 $1$。故 $C$ 可对角化。

取 $P$ 的列为 $(1,1,1)^{\top}, (1,-1,0)^{\top}, (1,0,-1)^{\top}$，则 $\det P = 3 \neq 0$，且
$$
P = \begin{pmatrix} 1 & 1 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{pmatrix}, \quad P^{-1} C P = \begin{pmatrix} 3 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.
$$

**结论。** $A$、$C$ 可对角化，$B$ 不可对角化。可见判断的关键是每个特征值的几何重数是否等于代数重数；$C$ 说明重特征值不妨碍对角化，$B$ 说明即使只差一个特征向量也会失败。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-040]] 可对角化的充要条件（几何重数等于代数重数）
- [[ALG-THM-039]] 不同特征值的特征向量线性无关
- [[ALG-DEF-038]] 可对角化的定义
- 由秩计算特征子空间维数
- 低秩矩阵的特征值结构

## 链接

- 前置：[[ALG-DEF-035]] 特征值与特征向量、[[ALG-DEF-038]] 可对角化
- 核心定理：[[ALG-THM-040]] 可对角化充要条件、[[ALG-THM-039]] 特征向量无关性
- 相关例题：[[ALG-EX-016]] 求特征值、特征向量并对角化
- 相关例题：[[ALG-EX-039]] 特征值与最小多项式
