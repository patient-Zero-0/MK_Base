---
title: "线性相关性与替换定理应用"
type: example
id: ALG-EX-032
subject: algebra
chapter: 03-linear-equations
tags:
  - 线性相关
  - 替换定理
  - 秩
depends:
  - ALG-DEF-018
  - ALG-DEF-019
  - ALG-THM-020
  - ALG-THM-021
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3 例题"
difficulty: 4
illustrates:
  - ALG-THM-020
  - ALG-THM-021
related:
  - ALG-EX-009
  - ALG-THM-022
---

## 题目

**(1)** 判断 $\mathbb{R}^3$ 中的向量组
$$
\alpha_1 = (1,0,1),\quad \alpha_2 = (0,1,1),\quad \alpha_3 = (1,1,2),\quad \alpha_4 = (1,-1,0)
$$
是否线性相关，求它的一个极大无关组，并把其余向量用极大无关组表示。

**(2)** 设 (I)：$\alpha_1 = (1,0,0)$，$\alpha_2 = (0,1,0)$ 线性无关，(II)：$\beta_1 = (1,1,1)$，$\beta_2 = (0,1,1)$，$\beta_3 = (0,0,1)$。验证 (I) 可由 (II) 线性表示，并按替换定理的构造，用 $\alpha_1, \alpha_2$ 替换 (II) 中的向量，使所得向量组与 (II) 等价。

## 分析

**(1)** 四个向量在 $\mathbb{R}^3$ 中，向量个数大于维数，由 [[ALG-THM-020]] 立即判定它们线性相关。进一步求极大无关组时，把向量按列排成矩阵作行变换：主元列给出极大无关组，自由列的坐标给出线性组合系数。

**(2)** 直接验证 $\alpha_1 = \beta_1 - \beta_2$、$\alpha_2 = \beta_2 - \beta_3$ 即可。替换定理的构造是：把 $\alpha$ 写成当前向量组的线性组合，挑选系数非零的向量解出并用 $\alpha$ 顶替；每一步都保持新旧向量组等价，这样替换后才张成同一子空间。

## 解答

**解：**

**(1)** 把向量按列排成矩阵并作初等行变换：
$$
\begin{pmatrix}
1 & 0 & 1 & 1 \\
0 & 1 & 1 & -1 \\
1 & 1 & 2 & 0
\end{pmatrix}
\rightarrow \begin{pmatrix}
1 & 0 & 1 & 1 \\
0 & 1 & 1 & -1 \\
0 & 0 & 0 & 0
\end{pmatrix}.
$$
主元列为第 $1, 2$ 列，故秩为 $2$，$\{\alpha_1, \alpha_2\}$ 是极大无关组，且
$$
\alpha_3 = \alpha_1 + \alpha_2,\qquad \alpha_4 = \alpha_1 - \alpha_2.
$$
直接验证：$\alpha_1 + \alpha_2 = (1,1,2) = \alpha_3$，$\alpha_1 - \alpha_2 = (1,-1,0) = \alpha_4$，正确。

**(2)** 验证表示式：
$$
\alpha_1 = \beta_1 - \beta_2,\qquad \alpha_2 = \beta_2 - \beta_3.
$$
**第一步**：由 $\alpha_1 = 1 \cdot \beta_1 + (-1)\cdot \beta_2$ 解出 $\beta_1 = \alpha_1 + \beta_2$，故 $(\alpha_1, \beta_2, \beta_3)$ 与 (II) 等价。

**第二步**：把 $\alpha_2 = 1 \cdot \beta_2 + (-1)\cdot \beta_3$ 视为当前向量组的组合，解出 $\beta_2 = \alpha_2 + \beta_3$，故 $(\alpha_1, \alpha_2, \beta_3)$ 与 (II) 等价。

新组 $(\alpha_1, \alpha_2, \beta_3)$ 恰为 $\mathbb{R}^3$ 的标准单位向量组，显然张成整个 $\mathbb{R}^3$，与 (II) 等价；且 $r = 2 \leq s = 3$，符合替换定理的结论。$\blacksquare$

## 关键技巧

- **个数超过维数直接判定相关**：[[ALG-THM-020]] 可以免去计算，是判断相关性的第一步。
- **按列排矩阵**：行变换保持列之间的线性关系，主元列直接对应原向量组的极大无关组。
- **替换定理的构造可执行**：每次挑选当前表示式中系数非零的向量替换；随意选取被替换的向量可能破坏等价性（参见变式 2）。

## 变式

- **变式 1**：把 (2) 中的 (I) 换成 $\alpha_1 = (1,0,0)$、$\alpha_2 = (0,1,0)$、$\alpha_3 = (1,1,0)$，说明替换定理的条件不满足时结论可能失效。
- **变式 2**：取 (I)：$\alpha_1 = 0$，$\alpha_2 = (1,0,0)$；(II)：$\beta_1 = (1,0,0)$。验证 $r = 2 > s = 1$，并说明替换定理为何失效。
- **变式 3**：用替换定理证明：两个等价的线性无关向量组所含向量个数相同。

## 链接

- 演示定理：[[ALG-THM-020]] 线性相关性判定、[[ALG-THM-021]] 替换定理
- 前置概念：[[ALG-DEF-018]]、[[ALG-DEF-019]]；相关例题：[[ALG-EX-009]]
- 后续：[[ALG-THM-022]] 行秩等于列秩、[[ALG-EX-033]] 矩阵秩的性质
