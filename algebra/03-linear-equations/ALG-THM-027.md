---
title: "相容性判定（系数矩阵与增广矩阵同秩）"
type: theorem
id: ALG-THM-027
subject: algebra
chapter: 03-linear-equations
tags:
  - 线性方程组
  - 相容性
  - 增广矩阵
depends:
  - ALG-DEF-020
  - ALG-DEF-021
  - ALG-THM-022
  - ALG-THM-025
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.4"
difficulty: 2
related:
  - ALG-THM-026
corollaries: []
applications:
  - "机器学习：正规方程的可解性判定，判断最小二乘问题是否存在精确解"
  - "电路分析：基尔霍夫方程组相容性对应电路是否具有满足全部约束的稳态"
---

## 条件

设 $A$ 是数域 $K$ 上的 $m \times n$ 矩阵，$b \in K^m$，$(A \mid b)$ 是把 $b$ 添为第 $n + 1$ 列所得的增广矩阵。考虑非齐次线性方程组 $A x = b$。

## 结论

**相容性判据**：$A x = b$ 有解，当且仅当
$$
\operatorname{rank}(A) = \operatorname{rank}(A \mid b).
$$

**无解的等价刻画**：$A x = b$ 无解，当且仅当 $\operatorname{rank}(A \mid b) = \operatorname{rank}(A) + 1$。

**解的个数**：在相容的前提下，令 $r = \operatorname{rank}(A)$。若 $r = n$，则方程组有唯一解；若 $r < n$，则方程组有无穷多解，自由参数个数为 $n - r$。

## 几何/直觉理解

把 $A$ 的列向量记为 $C_1, \ldots, C_n$，则 $A x = b$ 有解等价于 $b$ 是这些列向量的线性组合，即 $b \in \operatorname{col}(A)$。增广矩阵 $(A \mid b)$ 的列空间是 $\operatorname{col}(A)$ 再添上 $b$：若 $b$ 本来就在 $\operatorname{col}(A)$ 中，添上它不扩大列空间，秩不变；若 $b \notin \operatorname{col}(A)$，它会把列空间维数撑大至少一维，而只添一列至多增加一维。所以“相容”与“增广秩等于系数秩”是一回事。

用几何图像看：相容意味着所有约束平面有公共交点。$r = n$ 时交点唯一（$n$ 个独立约束把点钉死）；$r < n$ 时交集是直线、平面或更高维的“平原”，有无穷多个点。自由参数个数 $n - r$ 与方程个数 $m$ 无关：多出来的方程若与已有方程相关，不会减少自由度。

## 证明

**证明：**

**第一步：相容的等价刻画。** $A x = b$ 有解等价于存在 $x_1, \ldots, x_n$ 使 $x_1 C_1 + \cdots + x_n C_n = b$，即 $b \in \operatorname{col}(A)$。由于 $\operatorname{col}(A) \subseteq \operatorname{col}(A \mid b)$ 恒成立，故
$$
b \in \operatorname{col}(A) \iff \operatorname{col}(A \mid b) = \operatorname{col}(A) \iff \operatorname{rank}(A \mid b) = \operatorname{rank}(A),
$$
其中用到了“有包含关系的两个子空间维数相等当且仅当它们相等”。**第二步：无解的等价刻画。** 增广矩阵只多一列，故 $\operatorname{rank}(A) \leq \operatorname{rank}(A \mid b) \leq \operatorname{rank}(A) + 1$。由第一步，无解等价于两者不相等，因此只能相差 $1$。

**第三步：相容时解的个数。** 设 $r = \operatorname{rank}(A)$，取定特解 $x_0$。由 [[ALG-THM-026]]，解集为 $x_0 + N(A)$；由 [[ALG-THM-025]] 知 $\dim N(A) = n - r$。若 $r = n$，则 $N(A) = \{0\}$，解集只有一个元素 $x_0$。若 $r < n$，则 $N(A)$ 含非零向量 $\eta$，故 $x_0 + c\eta$（$c \in K$）对每个 $c$ 都是解，且不同 $c$ 给出不同解；$K$ 有无穷多元素（如 $\mathbb{R}$），故有无穷多解，自由参数个数为 $n - r$。$\blacksquare$

## 常见错误

- ✗ 只根据方程个数与未知量个数的关系判断解的情况。反例：$x + y + z = 0$ 与 $x + y + z = 1$（$m = 2 < n = 3$）无解；而把 $x = 1$ 重复成三个方程时 $m > n$ 仍有解。判据只能是秩的比较。
- ✗ 认为 $\operatorname{rank}(A) = \operatorname{rank}(A \mid b) = n$ 与 $\operatorname{rank}(A) = \operatorname{rank}(A \mid b) = m$ 等价。唯一解需要 $\operatorname{rank}(A) = n$；若 $r = m < n$，即使相容也仍有无穷多解。- ✗ 只根据系数矩阵的秩断言有解，或认为无解时两个秩可能相差超过 $1$。反例：零矩阵 $O_{1 \times 1}$ 与 $b = 1$：$\operatorname{rank}(O) = 0$，$\operatorname{rank}(O \mid 1) = 1$，无解，恰差 $1$。

## 推论与应用

- **方阵情形**：$n$ 阶方阵 $A$ 的方程 $A x = b$ 有唯一解当且仅当 $\det A \neq 0$（[[ALG-THM-018]]）；此时解可用 Cramer 法则（[[ALG-THM-016]]）表示。
- **解集的精细描述**：相容时解集为 $n - r$ 维仿射子空间 $x_0 + N(A)$（[[ALG-THM-026]]）；$\operatorname{rank}(A \mid b)$ 与 $\operatorname{rank}(A)$ 的差刻画了“不相容的程度”。
- **最小二乘的视角**：一般 $A x = b$ 可能不相容，此时转而在列空间中寻找距离 $b$ 最近的点，得到正规方程 $A^{\mathrm{T}} A x = A^{\mathrm{T}} b$；该方程总有解，其相容性正是本定理在最小二乘情形的体现。典型应用见 [[ALG-EX-011]]、[[ALG-PROB-011]]、[[ALG-PROB-023]]。

## 链接

- 前置：[[ALG-DEF-020]] 矩阵的秩、[[ALG-DEF-021]] 齐次 / 非齐次方程组与解集
- 关键工具：[[ALG-THM-022]] 行秩等于列秩、[[ALG-THM-025]] 解空间维数
- 后续：[[ALG-THM-026]] 非齐次解的结构；例题：[[ALG-EX-011]]

## 跨专业应用

- **机器学习**：线性模型的最小二乘解由正规方程给出；判断最小二乘问题是否存在精确解（残差为零）就是判断 $b$ 是否属于 $A$ 的列空间，即判断 $\operatorname{rank}(A) = \operatorname{rank}(A \mid b)$。
- **电路分析**：基尔霍夫方程组由拓扑约束决定，其相容性对应电路是否具有满足全部约束的稳态；不相容意味着约束之间物理上互相矛盾。
