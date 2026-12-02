---
title: "秩的性质"
type: theorem
id: ALG-THM-023
subject: algebra
chapter: 03-linear-equations
tags:
  - 矩阵
  - 秩
  - 性质
  - 子式
depends:
  - ALG-THM-022
  - ALG-DEF-020
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3"
difficulty: 3
related:
  - ALG-THM-025
corollaries: []
applications:
  - "数值线性代数：矩阵乘法的秩不等式用于分析算法稳定性与误差传播"
  - "数据科学：低秩近似中矩阵乘法不会增加有效维度，秩不等式给出压缩上界"
---

## 条件

设 $A$ 是 $m \times n$ 矩阵，$B$ 是 $n \times p$ 矩阵；所有矩阵元素取自数域 $K$，$A + B$ 在两者同型时有定义。

## 结论

1. **初等变换不改变秩**：若 $B$ 由 $A$ 经初等行变换或初等列变换得到，则 $\operatorname{rank}(A) = \operatorname{rank}(B)$；特别地，行等价、列等价、等价的矩阵秩相同。
2. **秩的运算不等式**：$\operatorname{rank}(A B) \leq \min\{\operatorname{rank}(A), \operatorname{rank}(B)\}$；对同型矩阵，$\operatorname{rank}(A + B) \leq \operatorname{rank}(A) + \operatorname{rank}(B)$。
3. **子式刻画**：$\operatorname{rank}(A)$ 等于 $A$ 的非零子式的最高阶数；即 $\operatorname{rank}(A) = r$ 当且仅当 $A$ 有非零 $r$ 阶子式且所有 $r+1$ 阶子式全为零。

## 几何/直觉理解

秩衡量矩阵承载的“信息维度”：初等变换是可逆的坐标改写，不丢也不造信息；乘法是线性映射的复合，像空间维度不超过任一环节的像空间维度；加法是两个像空间的叠加，张成维数至多相加。子式刻画把秩解释为“用 $r$ 行、$r$ 列切出的局部投影”可达的最大可逆阶数：局部能切出多大的可逆块，整体就有多少个独立方向。

## 证明

**证明：**

**(1)** 行变换等于左乘可逆矩阵 $P$：行空间不变，故行秩不变；列向量之间的线性关系在左乘可逆矩阵下保持不变，故列秩不变。由 [[ALG-THM-022]]，秩不变。列变换对称。

**(2)** $A B$ 的每一列是 $A$ 的列的线性组合，故 $\operatorname{col}(A B) \subseteq \operatorname{col}(A)$，从而 $\operatorname{rank}(A B) \leq \operatorname{rank}(A)$；同理 $A B$ 的每一行是 $B$ 的行的线性组合，故 $\operatorname{rank}(A B) \leq \operatorname{rank}(B)$。

**(3)** $(A + B)x = A x + B x \in \operatorname{col}(A) + \operatorname{col}(B)$，故 $\operatorname{col}(A + B) \subseteq \operatorname{col}(A) + \operatorname{col}(B)$。取两个列空间各自的基，其并张成 $\operatorname{col}(A) + \operatorname{col}(B)$，故 $\dim(\operatorname{col}(A) + \operatorname{col}(B)) \leq \operatorname{rank}(A) + \operatorname{rank}(B)$，即 $\operatorname{rank}(A + B) \leq \operatorname{rank}(A) + \operatorname{rank}(B)$。

**(4)** 先证“有非零 $r$ 阶子式则秩至少为 $r$”：该子式对应的 $r$ 行限制在这 $r$ 列上构成可逆矩阵，故这 $r$ 行线性无关，所以 $\operatorname{rank}(A) \geq r$。

再证“秩为 $r$ 时有非零 $r$ 阶子式”。取 $A$ 的 $r$ 个线性无关的行组成下标集 $I$，取 $r$ 个线性无关的列组成下标集 $J$；$J$ 是列向量组的极大无关组，故每列都是 $J$ 中列的线性组合。若 $A[I, J]$ 奇异，则存在非零向量 $c$ 使 $c^{\mathrm{T}} A[I, J] = 0$；把 $I$ 中各行以 $c$ 为系数作组合，所得行向量在列 $J$ 上为零，从而在所有列上为零，这与 $I$ 中各行线性无关矛盾。故 $A[I, J]$ 可逆，是 $A$ 的非零 $r$ 阶子式，且所有 $r+1$ 阶子式全为零。$\blacksquare$

## 常见错误

- ✗ 认为 $\operatorname{rank}(A B)$ 等于 $\operatorname{rank}(A)\operatorname{rank}(B)$ 或自动取到最小值。反例：$A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$，$B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$，两者秩都为 $1$，但 $A B = O$，秩为 $0$。
- ✗ 认为 $\operatorname{rank}(A + B) = \operatorname{rank}(A) + \operatorname{rank}(B)$。反例：$A = I_2$，$B = -I_2$，右边为 $4$，左边为 $0$。
- ✗ 用“存在非零 $r$ 阶子式”直接断言秩等于 $r$。它只说明秩至少为 $r$；例如 $I_2$ 有非零 $1$ 阶子式，秩不是 $1$。还须所有 $r+1$ 阶子式全为零。

## 推论与应用

- **等价不变性**：若 $P, Q$ 可逆，则 $\operatorname{rank}(P A Q) = \operatorname{rank}(A)$。由 (2) 得 $\leq$，再由 $A = P^{-1}(P A Q)Q^{-1}$ 反向应用 (2) 得 $\geq$。
- **实矩阵的 $A^{\mathrm{T}} A$**：$\operatorname{rank}(A^{\mathrm{T}} A) = \operatorname{rank}(A)$。由 (2) 得 $\leq$；而 $A^{\mathrm{T}} A x = 0$ 推出 $\|A x\|_2^2 = 0$，即 $A x = 0$，两者零空间相同，再由 [[ALG-THM-025]] 得等号。这是最小二乘正规方程可解性的关键；Sylvester 与 Frobenius 不等式的证明见 [[ALG-PROB-012]]。

## 链接

- 前置：[[ALG-THM-022]]、[[ALG-DEF-020]]；后续：[[ALG-THM-025]]、[[ALG-THM-027]]
- 例题与习题：[[ALG-EX-033]]、[[ALG-PROB-012]]

## 跨专业应用

- **数值线性代数**：矩阵乘法的秩不等式用于分析算法稳定性与误差传播；实际计算中常用奇异值阈值判定“数值秩”。- **数据科学**：矩阵乘法不会增加有效维度，秩不等式给出压缩与降维的上界；推荐系统矩阵的秩刻画潜在因子的个数。
