---
title: "求特征值、特征向量并对角化"
type: example
id: ALG-EX-016
subject: algebra
chapter: 05-linear-maps
tags:
  - 特征值
  - 特征向量
  - 对角化
  - 重数
depends:
  - ALG-DEF-035
  - ALG-DEF-036
  - ALG-DEF-038
  - ALG-THM-039
  - ALG-THM-040
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.3、§5.4"
difficulty: 3
illustrates:
  - ALG-DEF-038
  - ALG-THM-039
  - ALG-THM-040
related:
  - ALG-PROB-018
  - ALG-EX-039
---

## 题目

设
$$
A = \begin{pmatrix} 4 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \qquad
B = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}.
$$

1. 求 $A$ 的特征值与特征向量；判断 $A$ 是否可对角化，若可，求可逆矩阵 $P$ 与对角矩阵 $D$ 使 $P^{-1} A P = D$；
2. 判断 $B$ 是否可对角化，并说明理由；
3. 比较 $A$ 与 $B$ 的 $\lambda = 2$ 的两种重数，说明"有重特征值"与"不可对角化"的关系。

## 分析

两个矩阵的特征多项式都含因子 $(\lambda - 2)^2$，但结论不同。判别对角化的标准是每个特征值的几何重数等于代数重数，也就是 $\dim \ker(A - \lambda I) = n - \operatorname{rank}(A - \lambda I)$ 要正好等于该特征值在特征多项式中的重数。

$A$ 的 $\lambda = 2$ 对应的特征子空间由 $2x_1 + x_2 = 0$ 刻画，其中的 $x_3$ 可以自由取，因此是二维的；$B$ 的 $\lambda = 2$ 只留下一个特征向量。关键区别就在这里，而不在"特征值有没有重根"。

## 解答

**解：**

**第 1 问。** 展开特征多项式：
$$
\chi_A(\lambda) = \det(\lambda I - A) = (\lambda - 4)(\lambda - 2)^2.
$$
特征值为 $\lambda_1 = 4$ 与 $\lambda_2 = 2$（代数重数为 $2$）。

对 $\lambda = 4$，解 $(A - 4I)x = 0$，即 $x_2 = 0$、$x_3 = 0$，得 $v_1 = (1, 0, 0)$。

对 $\lambda = 2$，$A - 2I = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$，方程给出 $2x_1 + x_2 = 0$，$x_3$ 自由，故可取
$$
v_2 = (-1, 2, 0), \quad v_3 = (0, 0, 1).
$$
由 [[ALG-THM-039]]，不同特征值的特征向量线性无关，所以 $v_1$ 与 $v_2, v_3$ 中的每个向量都无关；又 $v_2, v_3$ 不成比例，故 $P$ 的三列线性无关。取
$$
P = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad
D = \operatorname{diag}(4, 2, 2).
$$
$\det P = 2 \neq 0$，直接计算得 $P^{-1} A P = D$，故 $A$ 可对角化。

**第 2 问。** $\chi_B(\lambda) = (\lambda - 2)^2(\lambda - 3)$。对 $\lambda = 2$，
$$
B - 2I = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}
$$
的秩为 $2$，故 $\dim \ker(B - 2I) = 3 - 2 = 1 < 2$。几何重数小于代数重数，由 [[ALG-THM-040]]，$B$ 不可对角化。

**第 3 问。** $A$ 的 $\lambda = 2$ 的代数重数与几何重数都等于 $2$；$B$ 的 $\lambda = 2$ 的代数重数为 $2$，几何重数只有 $1$。可见重特征值本身并不妨碍对角化，不可对角化发生在某个特征值的几何重数严格小于代数重数时。特别地，若 $n$ 阶矩阵有 $n$ 个互异的特征值，则它一定可对角化。$\blacksquare$

## 关键技巧

- **先分解特征多项式**：得到特征值及其代数重数，再逐个求特征子空间。
- **几何重数公式**：$\dim \ker(A - \lambda I) = n - \operatorname{rank}(A - \lambda I)$。
- **可逆性验算**：求出 $P$ 后检查 $\det P \neq 0$，并抽查 $P^{-1} A P$ 的一列。

## 变式

- **变式 1**：把 $A$ 的 $(3,3)$ 元改成 $1$，判断新矩阵是否可对角化。
- **变式 2**：把 $A$ 的 $(1,2)$ 元改成 $2$，求 $\lambda = 2$ 的特征子空间维数，判断是否仍可对角化。
- **变式 3**：证明：特征值的几何重数总不超过它的代数重数。

## 链接

- 演示概念：[[ALG-DEF-038]] 可对角化
- 演示定理：[[ALG-THM-039]] 不同特征值的特征向量线性无关、[[ALG-THM-040]] 可对角化充要条件
- 前置概念：[[ALG-DEF-035]] 特征值与特征向量、[[ALG-DEF-036]] 特征多项式
- 相关习题：[[ALG-PROB-018]] 对角化判定与计算
- 相关例题：[[ALG-EX-039]] 最小多项式与对角化判定
