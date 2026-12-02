---
title: "补空间的存在性"
type: theorem
id: ALG-THM-035
subject: algebra
chapter: 04-linear-spaces
tags:
  - 补空间
  - 直和
  - 基扩充
depends:
  - ALG-DEF-024
  - ALG-DEF-026
  - ALG-DEF-029
  - ALG-THM-029
  - ALG-THM-031
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.5"
difficulty: 4
related:
  - ALG-THM-030
  - ALG-THM-034
  - ALG-DEF-031
  - ALG-EX-037
  - ALG-PROB-015
corollaries: []
applications:
  - "数值线性代数：最小二乘把向量分解为列空间分量与正交补分量，正交补是补空间的特例"
  - "计算机图形与机器人学：按独立自由度把状态或位姿空间分解为直和"
  - "泛函分析：有限维子空间的补空间对应连续投影算子"
---

## 条件

设 $V$ 是域 $F$ 上的有限维线性空间，$W$ 是 $V$ 的子空间，记 $n = \dim V$，$m = \dim W$；直和的定义见 [[ALG-DEF-029]]。

## 结论

存在 $V$ 的子空间 $U$，使
$$
V = W \oplus U.
$$
称 $U$ 为 $W$ 的**补空间**，其维数为
$$
\dim U = \dim V - \dim W.
$$
补空间一般不唯一，但维数唯一。

## 几何/直觉理解

把 $V$ 想成一座房间，$W$ 是其中已定的一部分方向。补空间要做两件事：补齐——$W$ 与 $U$ 的方向合起来覆盖整个房间；不重叠——两者的公共方向只有零。例如三维空间中平面的补空间可以是任意一条不在平面内的过原点直线。

补空间不唯一，但缺的方向数是客观的：$n$ 维空间去掉 $m$ 维子空间，任何补空间都恰好补齐 $n-m$ 个方向。

## 证明

**证明：** 取 $W$ 的一组基 $\alpha_1, \ldots, \alpha_m$（空组对应 $m = 0$）。由基扩充定理（[[ALG-THM-029]]），可补充 $\beta_1, \ldots, \beta_{n-m}$，使
$$
\alpha_1, \ldots, \alpha_m, \beta_1, \ldots, \beta_{n-m}
$$
成为 $V$ 的基。令 $U = \operatorname{span}(\beta_1, \ldots, \beta_{n-m})$。

任取 $v \in V$，按这组基展开得 $v = \sum_i a_i \alpha_i + \sum_j b_j \beta_j$，前一部分在 $W$、后一部分在 $U$，故 $V \subseteq W + U$；又 $W, U \subseteq V$ 且 $W + U$ 是子空间（[[ALG-DEF-029]]），故反向包含成立。若 $x \in W \cap U$，则 $x = \sum_i a_i \alpha_i = \sum_j b_j \beta_j$，相减得基的一个线性关系，由线性无关性得 $x = 0$，从而 $V = W \oplus U$（[[ALG-DEF-029]]）。

最后，$U$ 以 $\beta_1, \ldots, \beta_{n-m}$ 为基，故 $\dim U = n - m$。若 $V = W \oplus U'$ 是任一分解，由直和维数公式（[[ALG-THM-031]]、[[ALG-THM-030]]）得 $\dim V = \dim W + \dim U'$，故 $\dim U' = n - m$ 与选法无关。当 $W = \{0\}$ 时 $V = U'$，当 $W = V$ 时 $U' \subseteq W$ 且 $U' \cap W = \{0\}$，故 $U' = \{0\}$。$\blacksquare$

## 常见错误

- ✗ 认为补空间唯一。反例：$\mathbb{R}^2$ 中 $W = \operatorname{span}\{(1,0)\}$，$U_1 = \operatorname{span}\{(0,1)\}$ 与 $U_2 = \operatorname{span}\{(1,1)\}$ 都是补空间。
- ✗ 把补空间与集合的补集混为一谈。反例：$W = \operatorname{span}\{(1,0)\}$ 的集合补集不含零向量，不是子空间；而补空间 $U = \operatorname{span}\{(0,1)\}$ 与 $W$ 共享零向量。
- ✗ 只验证两个条件中的一个。反例：$\mathbb{R}^3$ 中 $W = \operatorname{span}\{e_1\}$、$U = \operatorname{span}\{e_2\}$ 交集为零，但 $W + U$ 只是平面；$\mathbb{R}^2$ 中取 $U = \mathbb{R}^2$，和是全体但交集非零。
- ✗ 把补空间与正交补等同。一般线性空间没有内积；有内积时正交补也只是补空间的一种特殊选法。

## 推论与应用

- 唯一分解：每个 $v \in V$ 唯一写成 $v = w + u$，据此可定义沿 $U$ 到 $W$ 的投影 $P: V \to V$，满足 $P^2 = P$、$\operatorname{Im} P = W$、$\ker P = U$。
- 商空间：若 $V = W \oplus U$，则 $V/W \cong U$（[[ALG-DEF-031]]、[[ALG-THM-033]]）。
- 维数唯一：任何补空间的维数都是 $\dim V - \dim W$。
- 典型计算见 [[ALG-EX-037]]，练习见 [[ALG-PROB-015]]。

## 链接

- 前置：[[ALG-DEF-024]] 子空间、[[ALG-DEF-026]] 基与维数、[[ALG-DEF-029]] 直和、[[ALG-THM-029]] 基扩充定理
- 判定：[[ALG-THM-030]] 维数公式、[[ALG-THM-031]] 直和的等价判定、[[ALG-THM-034]] 子空间维数上界
- 延伸：[[ALG-DEF-031]] 商空间
- 例题与练习：[[ALG-EX-037]]、[[ALG-PROB-015]]

## 跨专业应用

- **数值线性代数**：矩阵的列空间与它的正交补给出直和分解，最小二乘把向量投影到列空间、残差落在正交补中。
- **计算机图形与机器人学**：状态或位姿空间常按独立自由度分成直和分量，补空间描述"其余自由度"，不同分量可以独立处理。
- **泛函分析**：有限维子空间在赋范空间中总有补空间，对应有界投影算子；无限维闭子空间则不一定可补。
