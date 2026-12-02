---
title: "秩与解结构综合"
type: problem
id: ALG-PROB-023
subject: algebra
chapter: 03-linear-equations
tags:
  - 秩
  - 解空间
  - 综合
  - 证明
depends:
  - ALG-THM-022
  - ALG-THM-023
  - ALG-THM-025
  - ALG-THM-026
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3–§3.4 习题"
difficulty: 4
tests:
  - ALG-THM-022
  - ALG-THM-023
  - ALG-THM-024
  - ALG-THM-025
  - ALG-THM-026
related:
  - ALG-PROB-012
  - ALG-EX-034
---

## 题目

设 $A$ 是 $m \times n$ 实矩阵，$B$ 是 $n \times p$ 矩阵，$r = \operatorname{rank}(A)$。记 $N(M) = \{x \mid M x = 0\}$ 为矩阵 $M$ 的解空间。

1. 证明：$A B = O$ 当且仅当 $B$ 的每一列都属于 $N(A)$；并且此时 $\operatorname{rank}(B) \leq n - r$。
2. 证明：$N(B) \subseteq N(A B)$，并且 $N(A B) = N(B)$ 当且仅当 $\operatorname{rank}(A B) = \operatorname{rank}(B)$。
3. 设 $A$ 列满秩（即 $r = n$），证明对任意 $B$ 都有 $\operatorname{rank}(A B) = \operatorname{rank}(B)$，且 $N(A B) = N(B)$。
4. 举例说明第 2 问中 $N(B) \subsetneq N(A B)$ 可以真正发生。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：$A B$ 的第 $j$ 列等于 $A$ 乘 $B$ 的第 $j$ 列；再用秩-零化度关系 $\dim N(A) = n - r$（[[ALG-THM-025]]）把“列落在 $N(A)$ 中”转化为维数上界。
- 第 2 问：$B x = 0$ 蕴含 $A B x = 0$；两个解空间都是 $\mathbb{R}^p$ 的子空间，比较维数即可。
- 第 3 问：列满秩意味着 $N(A) = \{0\}$，故 $A B x = 0$ 等价于 $B x = 0$。
- 第 4 问：取 $A$ 为秩 $1$ 的 $2 \times 2$ 矩阵，$B$ 为把向量打到 $N(A)$ 里的矩阵。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**(1)** 设 $B = (b_1, \ldots, b_p)$ 按列分块，则 $A B = (A b_1, \ldots, A b_p)$。于是
$$
A B = O \iff A b_j = 0 \text{ 对每个 } j \iff b_j \in N(A) \text{ 对每个 } j.
$$
当 $A B = O$ 时，$B$ 的列空间 $\operatorname{col}(B)$ 是 $N(A)$ 的子空间，故
$$
\operatorname{rank}(B) = \dim \operatorname{col}(B) \leq \dim N(A) = n - r,
$$
最后一步用到 [[ALG-THM-025]]。

**(2)** 若 $x \in N(B)$，即 $B x = 0$，则 $A B x = A \cdot 0 = 0$，故 $x \in N(A B)$，即 $N(B) \subseteq N(A B)$。

因为 $B$ 与 $A B$ 都是 $n \times p$ 型矩阵（作用在 $\mathbb{R}^p$ 上），由 [[ALG-THM-025]]，
$$
\dim N(B) = p - \operatorname{rank}(B), \qquad \dim N(A B) = p - \operatorname{rank}(A B).
$$
所以
$$
N(A B) = N(B) \iff \dim N(A B) = \dim N(B) \iff \operatorname{rank}(A B) = \operatorname{rank}(B),
$$
其中第一个等价是因为 $N(B) \subseteq N(A B)$，包含关系下的两个有限维子空间相等当且仅当维数相等。

**(3)** 若 $r = n$，则 $\dim N(A) = n - r = 0$，即 $N(A) = \{0\}$。于是
$$
A B x = 0 \iff A(B x) = 0 \iff B x \in N(A) = \{0\} \iff B x = 0,
$$
故 $N(A B) = N(B)$。再由第 2 问的结论，$N(A B) = N(B)$ 等价于 $\operatorname{rank}(A B) = \operatorname{rank}(B)$，故 $\operatorname{rank}(A B) = \operatorname{rank}(B)$。

（也可以用 [[ALG-THM-023]] 的乘法不等式：$\operatorname{rank}(A B) \leq \operatorname{rank}(B)$；再由零空间相同及 [[ALG-THM-025]] 得等号。）

**(4)** 取
$$
A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix},\qquad
B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}.
$$
则 $\operatorname{rank}(A) = 1$，$N(A) = \operatorname{span}\{(0,1)^{\mathrm{T}}\}$，且 $A B = O$，故 $N(A B) = \mathbb{R}^2$。而 $B x = 0$ 等价于 $x$ 的第二个分量为零，故 $N(B) = \operatorname{span}\{(1,0)^{\mathrm{T}}\}$，维数为 $1$。于是 $N(B) \subsetneq N(A B)$，严格包含确实发生（此时 $\operatorname{rank}(A B) = 0 < 1 = \operatorname{rank}(B)$）。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-022]]：行秩等于列秩，$\operatorname{rank}(B) = \dim \operatorname{col}(B)$。
- [[ALG-THM-023]]：乘法的秩不等式 $\operatorname{rank}(A B) \leq \operatorname{rank}(B)$ 与零空间包含关系相互印证。
- [[ALG-THM-024]]：$N(A)$ 何时为零、何时含非零向量，对应齐次方程组有无非零解。
- [[ALG-THM-025]]：秩-零化度定理是本题所有维数计算的核心工具。
- [[ALG-THM-026]]：解空间的结构（齐次解空间与平移）贯穿本题；第 2 问正是“解空间相等”的秩刻画。
