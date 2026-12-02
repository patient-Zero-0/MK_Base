---
title: "矩阵秩的性质与行秩等于列秩"
type: example
id: ALG-EX-033
subject: algebra
chapter: 03-linear-equations
tags:
  - 矩阵
  - 秩
  - 行秩
  - 列秩
depends:
  - ALG-DEF-020
  - ALG-THM-022
  - ALG-THM-023
  - ALG-THM-025
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3 例题"
difficulty: 3
illustrates:
  - ALG-THM-022
  - ALG-THM-023
related:
  - ALG-EX-009
  - ALG-THM-027
---

## 题目

设
$$
A = \begin{pmatrix}
1 & 2 & 0 & 1 \\
0 & 1 & 1 & 1 \\
1 & 3 & 1 & 2
\end{pmatrix}.
$$

1. 用初等行变换求 $\operatorname{rank}(A)$，并求 $A$ 的列向量组的一个极大无关组，验证行秩等于列秩。
2. 验证 $\operatorname{rank}(A) = \operatorname{rank}(A^{\mathrm{T}})$。
3. 判断 $A^{\mathrm{T}} A$ 是否可逆，并求 $A^{\mathrm{T}} A x = 0$ 的解空间维数。

## 分析

行变换保持行空间，也保持列向量之间的线性关系（[[ALG-THM-019]]、[[ALG-THM-022]]）。因此化为 RREF 后：非零行个数等于行秩；主元列对应原矩阵的列构成列向量组的极大无关组。第 2 问由转置把行、列互换即得。第 3 问用 [[ALG-THM-023]] 的推论 $\operatorname{rank}(A^{\mathrm{T}} A) = \operatorname{rank}(A)$，再用 [[ALG-THM-025]] 计算零空间维数。

## 解答

**解：**

**(1)** 对 $A$ 作初等行变换：
$$
A \rightarrow \begin{pmatrix}
1 & 2 & 0 & 1 \\
0 & 1 & 1 & 1 \\
0 & 1 & 1 & 1
\end{pmatrix}
\rightarrow \begin{pmatrix}
1 & 2 & 0 & 1 \\
0 & 1 & 1 & 1 \\
0 & 0 & 0 & 0
\end{pmatrix}
\rightarrow \begin{pmatrix}
1 & 0 & -2 & -1 \\
0 & 1 & 1 & 1 \\
0 & 0 & 0 & 0
\end{pmatrix}.
$$
非零行有 $2$ 个，故行秩为 $2$；主元列为第 $1, 2$ 列，故第 $1, 2$ 列线性无关，且
$$
C_3 = -2C_1 + C_2,\qquad C_4 = -C_1 + C_2.
$$
直接验证：$-2(1,0,1)^{\mathrm{T}} + (2,1,3)^{\mathrm{T}} = (0,1,1)^{\mathrm{T}} = C_3$；$-(1,0,1)^{\mathrm{T}} + (2,1,3)^{\mathrm{T}} = (1,1,2)^{\mathrm{T}} = C_4$。故列向量组的秩也是 $2$，行秩等于列秩，$\operatorname{rank}(A) = 2$。

**(2)** $A^{\mathrm{T}}$ 的列就是 $A$ 的行，其列秩等于 $A$ 的行秩；转置不改变秩，故 $\operatorname{rank}(A^{\mathrm{T}}) = 2 = \operatorname{rank}(A)$。

**(3)** 由 [[ALG-THM-023]] 的推论，对实矩阵 $\operatorname{rank}(A^{\mathrm{T}} A) = \operatorname{rank}(A) = 2$。但 $A^{\mathrm{T}} A$ 是 $4 \times 4$ 矩阵，满秩应为 $4$，故它不可逆。由 [[ALG-THM-025]]，$A^{\mathrm{T}} A x = 0$ 的解空间维数为
$$
4 - \operatorname{rank}(A^{\mathrm{T}} A) = 4 - 2 = 2.
$$
这与 $A^{\mathrm{T}} A x = 0 \iff A x = 0$ 一致：后者的解空间维数也是 $4 - \operatorname{rank}(A) = 2$。$\blacksquare$

## 关键技巧

- **行变换的双重作用**：保持行空间（数非零行得行秩），同时保持列之间的线性关系（由主元列读出极大无关组）。
- **主元列要回溯原矩阵**：RREF 的主元列标号对应原矩阵中线性无关的列，不能直接拿 RREF 的列当原列。
- **秩的乘法结合转置**：实矩阵有 $\operatorname{rank}(A^{\mathrm{T}} A) = \operatorname{rank}(A)$，但 $A^{\mathrm{T}} A$ 的阶数是 $n \times n$，可逆性要看 $n$ 是否等于秩。
- **严格不等式可构造**：$A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$、$B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$ 满足 $\operatorname{rank}(A B) = 0 < \min\{1,1\}$；$A = I_2$、$B = -I_2$ 满足 $\operatorname{rank}(A+B) = 0 < 4$，可用于检验秩的加法与乘法不等式。

## 变式

- **变式 1**：对本题的 $A$ 求 $\operatorname{rank}(A A^{\mathrm{T}})$。提示：$A A^{\mathrm{T}}$ 是 $3 \times 3$ 矩阵，秩仍为 $2$，故不可逆。
- **变式 2**：把第三行改为 $(1,3,1,3)$，重新计算行秩与列秩，并解释为什么两者仍然相等。
- **变式 3**：若实矩阵 $A$ 满足 $A^{\mathrm{T}} A = O$，证明 $A = O$。提示：用 $\|A x\|_2^2 = x^{\mathrm{T}} A^{\mathrm{T}} A x = 0$。

## 链接

- 演示定理：[[ALG-THM-022]] 行秩等于列秩、[[ALG-THM-023]] 秩的性质
- 前置概念：[[ALG-DEF-020]] 矩阵的秩；相关例题：[[ALG-EX-009]]
- 后续应用：[[ALG-THM-025]] 解空间维数、[[ALG-THM-027]] 相容性判定
