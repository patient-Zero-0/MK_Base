---
title: "求向量组的秩与极大无关组"
type: example
id: ALG-EX-009
subject: algebra
chapter: 03-linear-equations
tags:
  - 向量组
  - 秩
  - 极大无关组
depends:
  - ALG-DEF-019
  - ALG-DEF-020
  - ALG-THM-022
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3 例题"
difficulty: 3
illustrates:
  - ALG-DEF-019
  - ALG-THM-022
related:
  - ALG-DEF-018
  - ALG-EX-032
---

## 题目

求向量组
$$
\alpha_1 = (1, 2, 1, 0)^{\mathrm{T}},\quad
\alpha_2 = (2, 1, 0, 1)^{\mathrm{T}},\quad
\alpha_3 = (1, -1, -1, 2)^{\mathrm{T}},\quad
\alpha_4 = (3, 0, -1, 3)^{\mathrm{T}}
$$
的秩和一个极大线性无关组，并把不属于极大无关组的向量用极大无关组线性表示。

## 分析

求向量组的秩有两种常用布局：把向量排成矩阵的**行**，或者排成矩阵的**列**。关键在于记住初等行变换的作用：

- 行变换保持**行空间**，所以若向量按行排列，阶梯形的非零行构成行空间的一组基，但它们通常是原行向量的**线性组合**，未必是原向量组中的向量；
- 行变换保持**列向量之间的线性关系**，所以若向量按列排列，RREF 的主元列标号直接告诉我们原矩阵中哪些列构成极大无关组。

本题要求“极大无关组”必须是原来那些 $\alpha_i$ 中的向量，因此把向量**按列**排成矩阵最方便：行变换后 RREF 的主元列是第 $1, 2, 3$ 列，就说明 $\alpha_1, \alpha_2, \alpha_3$ 是一个极大无关组；第 $4$ 列对应的坐标给出 $\alpha_4$ 的线性表示。

## 解答

**解：** 以 $A = (\alpha_1, \alpha_2, \alpha_3, \alpha_4)$ 为列构造矩阵，作初等行变换：

$$
A = \begin{pmatrix}
1 & 2 & 1 & 3 \\
2 & 1 & -1 & 0 \\
1 & 0 & -1 & -1 \\
0 & 1 & 2 & 3
\end{pmatrix}
\xrightarrow[r_3 \leftarrow r_3 - r_1]{r_2 \leftarrow r_2 - 2r_1}
\begin{pmatrix}
1 & 2 & 1 & 3 \\
0 & -3 & -3 & -6 \\
0 & -2 & -2 & -4 \\
0 & 1 & 2 & 3
\end{pmatrix}.
$$

将第 $2$ 行乘以 $-\frac{1}{3}$ 并把第 $4$ 行换到第 $2$ 行位置，再用它消去下方元素：

$$
\rightarrow \begin{pmatrix}
1 & 2 & 1 & 3 \\
0 & 1 & 1 & 2 \\
0 & 0 & 0 & 0 \\
0 & 0 & 1 & 1
\end{pmatrix}
\rightarrow \begin{pmatrix}
1 & 2 & 1 & 3 \\
0 & 1 & 1 & 2 \\
0 & 0 & 1 & 1 \\
0 & 0 & 0 & 0
\end{pmatrix}.
$$

继续向上消元化为 RREF：

$$
\rightarrow \begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 1 \\
0 & 0 & 1 & 1 \\
0 & 0 & 0 & 0
\end{pmatrix}.
$$

RREF 的主元列为第 $1, 2, 3$ 列，故 $\operatorname{rank}(\alpha_1, \alpha_2, \alpha_3, \alpha_4) = 3$，且 $\alpha_1, \alpha_2, \alpha_3$ 是一个极大线性无关组。

第 $4$ 列的坐标 $(0, 1, 1)^{\mathrm{T}}$ 给出线性关系
$$
\alpha_4 = 0 \cdot \alpha_1 + 1 \cdot \alpha_2 + 1 \cdot \alpha_3 = \alpha_2 + \alpha_3.
$$
直接验证：$(2,1,0,1)^{\mathrm{T}} + (1,-1,-1,2)^{\mathrm{T}} = (3,0,-1,3)^{\mathrm{T}} = \alpha_4$，正确。

又由关系式可解出 $\alpha_3 = \alpha_4 - \alpha_2$，而 $\alpha_1, \alpha_2, \alpha_4$ 仍线性无关，故 $\{\alpha_1, \alpha_2, \alpha_4\}$ 也是极大无关组——这说明极大无关组不唯一，但所含向量个数（秩）恒为 $3$。$\blacksquare$

## 关键技巧

- **按列排矩阵**：要求“原来的向量”构成的极大无关组时，把向量作为列向量，行变换后 RREF 的主元列标直接对应原向量组的极大无关组。
- **主元列与自由列**：主元列对应极大无关组的向量；自由列的坐标给出被表示向量的线性组合系数。
- **不要直接拿阶梯形非零行当原向量**：行变换后非零行是原行向量的组合，不是原向量。
- **验证**：把求出的线性关系代回原向量检查，能快速发现计算错误。

## 变式

- **变式 1**：把 $\alpha_i$ 按行排成矩阵并化为阶梯形，用“行变换不改变行秩”求秩；再通过解方程 $\sum c_i \alpha_i = 0$ 找出一个极大无关组，比较两种方法。
- **变式 2**：求 $\alpha_1 + \alpha_2$、$\alpha_2 + \alpha_3$、$\alpha_3 + \alpha_4$ 这三个向量组成的向量组的秩。提示：化为列矩阵后数主元列，或利用 [[ALG-EX-032]] 的替换思想。
- **变式 3**：设 $\beta = (1, 1, 1, 1)^{\mathrm{T}}$，判断 $\beta$ 能否由 $\alpha_1, \alpha_2, \alpha_3$ 线性表示；若能，写出表达式。
- **变式 4**：对含参数 $t$ 的向量组 $\alpha_1, \alpha_2, \alpha_3, (t, 0, 0, 0)^{\mathrm{T}}$ 讨论秩随 $t$ 的变化。

## 链接

- 演示概念：[[ALG-DEF-019]] 向量组的秩与极大无关组、[[ALG-THM-022]] 行秩等于列秩
- 前置概念：[[ALG-DEF-018]] 线性相关与无关
- 相关定理：[[ALG-THM-019]] Gauss 消元法、[[ALG-DEF-020]] 矩阵的秩
- 后续应用：[[ALG-EX-033]] 矩阵秩的性质、[[ALG-PROB-009]] 秩与线性相关性综合
