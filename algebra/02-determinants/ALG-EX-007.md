---
title: "用伴随矩阵判定可逆并求逆"
type: example
id: ALG-EX-007
subject: algebra
chapter: 02-determinants
tags:
  - 矩阵
  - 伴随矩阵
  - 逆矩阵
  - 代数余子式
depends:
  - ALG-DEF-015
  - ALG-THM-011
  - ALG-THM-017
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4"
difficulty: 3
illustrates:
  - ALG-DEF-015
  - ALG-THM-017
related:
  - ALG-EX-031
  - ALG-PROB-006
corollaries: []
applications: []
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

已知三阶矩阵
$$
A = \begin{pmatrix} 1 & 2 & -1 \\ 3 & 1 & 0 \\ -1 & 0 & 2 \end{pmatrix},
$$
判断 $A$ 是否可逆；若可逆，求 $A^{-1}$。

## 分析

由 [[ALG-THM-017]]，判断可逆只需算 $\det A$：非零则可逆，并可同时用公式
$$
A^{-1} = \frac{1}{\det A} A^*
$$
求逆。因此计算分三步：先算 $\det A$；再算全部 $9$ 个代数余子式 $A_{ij}$ 并按**转置**方式排成伴随矩阵 $A^*$；最后除以 $\det A$。

计算行列式时选零元素最多的行（列）展开。第 3 行含有两个零，按第 3 行展开只需算两个二阶行列式。计算代数余子式时要特别小心符号 $(-1)^{i+j}$ 与"先算余子式、再排伴随矩阵时转置"这两处，它们是本题最容易出错的地方。

## 解答

**解：** 按第 3 行展开计算 $\det A$：
$$
\det A = (-1) \cdot (-1)^{3+1}\det\begin{pmatrix} 2 & -1 \\ 1 & 0 \end{pmatrix} + 0 + 2 \cdot (-1)^{3+3}\det\begin{pmatrix} 1 & 2 \\ 3 & 1 \end{pmatrix}.
$$
其中 $\det\begin{pmatrix} 2 & -1 \\ 1 & 0 \end{pmatrix} = 1$，$\det\begin{pmatrix} 1 & 2 \\ 3 & 1 \end{pmatrix} = 1 - 6 = -5$，故
$$
\det A = (-1)\cdot 1 + 2 \cdot (-5) = -1 - 10 = -11 \neq 0.
$$
所以 $A$ 可逆。逐个计算代数余子式：
$$
\begin{aligned}
A_{11} &= \det\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix} = 2, &
A_{12} &= -\det\begin{pmatrix} 3 & 0 \\ -1 & 2 \end{pmatrix} = -6, &
A_{13} &= \det\begin{pmatrix} 3 & 1 \\ -1 & 0 \end{pmatrix} = 1, \\
A_{21} &= -\det\begin{pmatrix} 2 & -1 \\ 0 & 2 \end{pmatrix} = -4, &
A_{22} &= \det\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} = 1, &
A_{23} &= -\det\begin{pmatrix} 1 & 2 \\ -1 & 0 \end{pmatrix} = -2, \\
A_{31} &= \det\begin{pmatrix} 2 & -1 \\ 1 & 0 \end{pmatrix} = 1, &
A_{32} &= -\det\begin{pmatrix} 1 & -1 \\ 3 & 0 \end{pmatrix} = -3, &
A_{33} &= \det\begin{pmatrix} 1 & 2 \\ 3 & 1 \end{pmatrix} = -5.
\end{aligned}
$$
按转置方式排列（$(A^*)_{ij} = A_{ji}$）得
$$
A^* = \begin{pmatrix}
2 & -4 & 1 \\
-6 & 1 & -3 \\
1 & -2 & -5
\end{pmatrix},
\qquad
A^{-1} = \frac{1}{-11}A^* = \begin{pmatrix}
-\frac{2}{11} & \frac{4}{11} & -\frac{1}{11} \\
\frac{6}{11} & -\frac{1}{11} & \frac{3}{11} \\
-\frac{1}{11} & \frac{2}{11} & \frac{5}{11}
\end{pmatrix}.
$$
**验证：** 计算 $A A^{-1}$ 的第一行与三列：
$$
\begin{aligned}
&\left(1 \cdot \frac{-2}{11} + 2 \cdot \frac{6}{11} + (-1) \cdot \frac{-1}{11}\right) = \frac{-2+12+1}{11} = 1, \\
&\left(1 \cdot \frac{4}{11} + 2 \cdot \frac{-1}{11} + (-1) \cdot \frac{2}{11}\right) = \frac{4-2-2}{11} = 0, \\
&\left(1 \cdot \frac{-1}{11} + 2 \cdot \frac{3}{11} + (-1) \cdot \frac{5}{11}\right) = \frac{-1+6-5}{11} = 0.
\end{aligned}
$$
其余两行同理可得 $(0, 1, 0)$ 与 $(0, 0, 1)$，故 $A A^{-1} = I_3$。$\blacksquare$

## 关键技巧

- **先算行列式再求逆**：$\det A = 0$ 时逆矩阵不存在，不必浪费时间算代数余子式。
- **按零多的行（列）展开**：选择零元素最多的行（列）算行列式，能减少二阶余子式的计算量。
- **符号棋盘**：$A_{ij} = (-1)^{i+j} M_{ij}$，正负号按位置交替，不可漏掉。
- **伴随矩阵要转置**：$(A^*)_{ij} = A_{ji}$，把所有代数余子式按列摆放。
- **必须验证**：随机抽一行（列）与 $A^{-1}$ 做点乘，确认结果为单位矩阵的对应行（列）。

## 变式

- **变式 1**：对二阶矩阵 $B = \begin{pmatrix} 2 & 1 \\ 3 & 2 \end{pmatrix}$，用公式 $B^{-1} = \dfrac{1}{ad-bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ 求逆。提示：$\det B = 1$，$B^{-1} = \begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix}$。
- **变式 2**：求 $\det(A^{-1})$ 与 $\det(A^*)$。提示：$\det(A^{-1}) = 1/\det A = -1/11$，$\det(A^*) = (\det A)^{3-1} = 121$（见 [[ALG-THM-015]]）。
- **变式 3**：已知 $A$ 如本题，解矩阵方程 $A X = A^2 + A$。提示：左乘 $A^{-1}$ 得 $X = A + I$。

## 链接

- 演示定理：[[ALG-DEF-015]] 伴随矩阵、[[ALG-THM-017]] 矩阵可逆的充要条件
- 计算工具：[[ALG-THM-011]] 按行（列）展开
- 相关例题：[[ALG-EX-031]] 用行列式判定矩阵可逆并求逆
- 习题：[[ALG-PROB-006]] 伴随矩阵与逆矩阵
