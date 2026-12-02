---
title: "Jordan 标准形与实对称矩阵正交对角化"
type: example
id: ALG-EX-040
subject: algebra
chapter: 05-linear-maps
tags:
  - Jordan 标准形
  - 广义特征向量
  - 谱定理
  - 正交对角化
depends:
  - ALG-DEF-039
  - ALG-THM-040
  - ALG-THM-042
  - ALG-THM-043
  - ALG-THM-044
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4、§5.6"
difficulty: 4
illustrates:
  - ALG-THM-042
  - ALG-THM-043
  - ALG-THM-044
related:
  - ALG-EX-039
  - ALG-PROB-020
applications:
  - "主成分分析：协方差矩阵是实对称矩阵，正交对角化给出主成分方向"
  - "量子力学：自伴算子的谱定理保证实特征值与正交本征态"
---

## 题目

1. 求 $A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{pmatrix}$ 的 Jordan 标准形 $J$ 与最小多项式，并求可逆矩阵 $P$ 使 $P^{-1} A P = J$；
2. 设 $B = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$，求正交矩阵 $Q$ 使 $Q^{\top} B Q$ 为对角矩阵；
3. 用谱定理证明：实对称矩阵的不同特征值对应的特征向量相互正交。

## 分析

第 1 问先由特征值确定 Jordan 块。$A$ 的特征值为 $1$（代数重数 $2$）与 $2$，而 $\lambda = 1$ 的几何重数等于 $\dim \ker(A - I) = 1$，说明只有一个 Jordan 块，其大小为 $2$。于是 $J$ 由 $J_2(1)$ 与 $J_1(2)$ 组成，最小多项式为 $(\lambda - 1)^2(\lambda - 2)$。

求 $P$ 需要广义特征向量链：先解 $(A - I)v = 0$ 得到特征向量 $v$，再解 $(A - I)w = v$ 得到 $w$。把 $v$ 排在 $w$ 前面，非对角位置的 $1$ 才会出现在上方。第 2 问是谱定理的具体计算：实对称矩阵的特征向量已经相互正交，只需单位化。第 3 问用对称性与两个特征值方程对比即可。

## 解答

**解：**

**第 1 问。** 特征多项式为
$$
\chi_A(\lambda) = (\lambda - 1)^2(\lambda - 2).
$$
$A - I = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 1 \end{pmatrix}$ 的秩为 $2$，故 $\dim \ker(A - I) = 1$，$\lambda = 1$ 只有一个 Jordan 块。又 $\dim \ker(A - 2I) = 1$，所以
$$
J = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \quad m_A(\lambda) = (\lambda - 1)^2(\lambda - 2).
$$

求链：$v = (1,0,0)$ 满足 $(A - I)v = 0$；解 $(A - I)w = v$ 得 $w = (0,1,0)$；$u = (1,1,1)$ 满足 $(A - 2I)u = 0$。取
$$
P = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix},
$$
直接计算得 $P^{-1} A P = J$。

**第 2 问。** $\chi_B(\lambda) = (\lambda - 3)(\lambda - 1)$。对 $\lambda = 3$ 取特征向量 $(1,1)^{\top}$，对 $\lambda = 1$ 取 $(1,-1)^{\top}$，单位化后得
$$
Q = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \quad
Q^{\top} B Q = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}.
$$
验证：$Q^{\top} Q = I$，故 $Q$ 为正交矩阵。

**第 3 问。** 设 $C$ 是实对称矩阵，$Cx = \lambda x$，$Cy = \mu y$，且 $\lambda \neq \mu$。由 $C^{\top} = C$，
$$
\lambda x^{\top} y = (Cx)^{\top} y = x^{\top} C^{\top} y = x^{\top} C y = \mu x^{\top} y.
$$
故 $(\lambda - \mu) x^{\top} y = 0$。由 $\lambda \neq \mu$ 得 $x^{\top} y = 0$，即 $x$ 与 $y$ 正交。这正是谱定理 [[ALG-THM-044]] 中"不同特征值的特征向量自动正交"的依据。$\blacksquare$

## 关键技巧

- **块数看几何重数**：特征值 $\lambda$ 的 Jordan 块个数等于 $\dim \ker(A - \lambda I)$，总大小等于代数重数。
- **链的顺序**：把特征向量排在广义特征向量之前，Jordan 块的 $1$ 才会出现在对角线上方。
- **对称矩阵只差单位化**：不同特征值的特征向量自动正交；同一特征值内部再做正交化。
- **最小多项式定块大小**：$(\lambda - \lambda_0)^k$ 在最小多项式中的指数是最大 Jordan 块的阶数。

## 变式

- **变式 1**：把 $A$ 的 $(3,3)$ 元改成 $1$，求新矩阵的 Jordan 标准形与最小多项式。
- **变式 2**：对 $B$ 验证 $Q^{\top} B Q = \operatorname{diag}(3,1)$ 的具体数值，并说明为什么 $Q$ 的列恰好是单位特征向量。
- **变式 3**：若实对称矩阵有重特征值，如何得到一组完整的标准正交特征向量？

## 链接

- 演示定理：[[ALG-THM-043]] Jordan 标准形的存在与唯一、[[ALG-THM-044]] 实对称矩阵正交对角化
- 辅助定理：[[ALG-THM-042]] 最小多项式及其性质、[[ALG-THM-040]] 可对角化充要条件
- 前置概念：[[ALG-DEF-039]] 不变子空间、最小多项式与 Jordan 标准形
- 相关例题：[[ALG-EX-039]] 最小多项式与对角化判定
- 相关习题：[[ALG-PROB-020]] Jordan 标准形与谱定理综合

## 跨专业应用

- **主成分分析**：协方差矩阵是实对称矩阵，谱定理保证存在正交的特征向量基，按特征值大小排序即得主成分方向，这是数据降维的核心步骤。
- **量子力学**：自伴算子（对应实对称矩阵的推广）的谱定理保证特征值为实数、本征态可取为正交基，是量子测量假设的数学基础。
