---
title: "替换定理（Steinitz exchange）"
type: theorem
id: ALG-THM-021
subject: algebra
chapter: 03-linear-equations
tags:
  - 向量组
  - 替换定理
  - 秩
depends:
  - ALG-DEF-018
  - ALG-DEF-019
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3"
difficulty: 4
related:
  - ALG-THM-020
  - ALG-THM-022
corollaries: []
applications:
  - "线性规划：单纯形法的换基过程就是替换定理的具体实现，基变量被逐个替换"
  - "组合优化：拟阵的交换性质保证贪心算法能求出最大权独立集"
---

## 条件

设向量组 (I) $\alpha_1, \alpha_2, \ldots, \alpha_r$ 线性无关，并且 (I) 中的每个向量都可以由向量组 (II) $\beta_1, \beta_2, \ldots, \beta_s$ 线性表示。

## 结论

$r \leq s$；并且可以从 (II) 中适当选出 $r$ 个向量（必要时重新排列 (II) 的次序，设为 $\beta_1, \ldots, \beta_r$），用 $\alpha_1, \ldots, \alpha_r$ 逐个替换它们，使得替换后得到的向量组 $\alpha_1, \ldots, \alpha_r, \beta_{r+1}, \ldots, \beta_s$ 与 (II) 等价，即与 (II) 张成同一个子空间。

## 几何/直觉理解

替换定理描述一个“逐个顶替”的过程：原来班子 (II) 里有冗余成员，(I) 则是精简且互不替代的班子。既然 (I) 的每个人都能由 (II) 合成，就可以让 (I) 的人逐个顶替 (II) 中的人，每一步都保持张成的子空间不变。因 (I) 互不替代，每次顶替都要消耗 (II) 中一个尚未被换掉的新人，故 (II) 的人数不能少于 (I)——这就是 $r \leq s$。对比：若 (I) 本身线性相关，顶替就可能把信息挤在同一方向上，$r \leq s$ 未必成立；所以“线性无关”是关键条件。

## 证明

**证明：** 对 $r$ 作归纳。

**基础情形** $r = 1$：$\alpha_1 \neq 0$（单个向量线性无关当且仅当它非零，见 [[ALG-DEF-018]]）。设 $\alpha_1 = \sum_{j=1}^{s} k_j \beta_j$，则至少有一个系数非零；重排使 $k_1 \neq 0$，于是
$$
\beta_1 = \frac{1}{k_1}\left( \alpha_1 - \sum_{j=2}^{s} k_j \beta_j \right),
$$
故 $(\alpha_1, \beta_2, \ldots, \beta_s)$ 与 (II) 等价，且 $s \geq 1 = r$。

**归纳步骤**：设 $t < r$，且已经重排 (II) 使得向量组
$$
(\mathrm{III}) \quad \alpha_1, \ldots, \alpha_t, \beta_{t+1}, \ldots, \beta_s
$$
与 (II) 等价。因为 (I) 中每个向量都能由 (II) 表示，而 (III) 与 (II) 等价，所以 $\alpha_{t+1}$ 可由 (III) 线性表示：
$$
\alpha_{t+1} = \sum_{i=1}^{t} c_i \alpha_i + \sum_{j=t+1}^{s} d_j \beta_j.
$$
若所有 $d_j = 0$，则 $\alpha_{t+1}$ 可由 $\alpha_1, \ldots, \alpha_t$ 线性表示，这与 (I) 线性无关矛盾。故存在某个 $j \in \{t+1, \ldots, s\}$ 使 $d_j \neq 0$；重排下标，使 $d_{t+1} \neq 0$，则可解出
$$
\beta_{t+1} = \frac{1}{d_{t+1}}\left( \alpha_{t+1} - \sum_{i=1}^{t} c_i \alpha_i - \sum_{j=t+2}^{s} d_j \beta_j \right).
$$
于是 $\beta_{t+1}$ 可由 $(\alpha_1, \ldots, \alpha_{t+1}, \beta_{t+2}, \ldots, \beta_s)$ 表示，而后者显然可由 (III) 表示，故新向量组与 (III)（从而是与 (II)）等价。归纳进行到 $t = r$ 时，必须有下标 $r \leq s$ 使 $\beta_r$ 存在，因此 $r \leq s$；同时得到与 (II) 等价的向量组 $\alpha_1, \ldots, \alpha_r, \beta_{r+1}, \ldots, \beta_s$。$\blacksquare$

## 常见错误

- ✗ 漏掉 (I) 线性无关的条件。反例：在 $\mathbb{R}^2$ 中取 (I)：$\alpha_1 = 0$，$\alpha_2 = (1,0)$；(II)：$\beta_1 = (1,0)$。两个 $\alpha$ 都能由 $\beta_1$ 表示，但 $r = 2 > s = 1$，结论不成立。原因正是 (I) 相关，归纳步骤中“$\alpha_{t+1}$ 不能由前 $t$ 个 $\alpha$ 表示”这句话失效。
- ✗ 认为可以随意选定 (II) 中要替换的 $r$ 个向量。反例：在 $\mathbb{R}^3$ 中取 (II)：$\beta_1 = (1,0,0)$，$\beta_2 = (0,1,0)$，$\beta_3 = (0,0,1)$；(I)：$\alpha_1 = \beta_1$，$\alpha_2 = \beta_2$。若选择替换 $\beta_2, \beta_3$，新组为 $\{\beta_1, \alpha_1, \alpha_2\}$，只张成二维平面，与 (II) 不等价。定理只保证存在适当的选法，并非任选 $r$ 个都行。
- ✗ 把“等价向量组”误当成“含相同个数的向量组”。等价只要求能互相线性表示；(II) 多出的 $\beta_{r+1}, \ldots, \beta_s$ 在替换后仍保留，但已经变得可由前面的 $\alpha$ 表示，因此个数可以不同。

## 推论与应用

- **等价向量组的秩相同**：设 (I) 与 (II) 等价，分别取它们的极大无关组 (I')、(II')；由 (I') 可由 (II') 表示及替换定理得 (I') 的个数不超过 (II') 的个数，对称地反向应用即得两者个数相同。这就证明了向量组的秩与极大无关组的选取无关（[[ALG-DEF-019]]）。
- **秩的稳定性**：向量组的秩不超过其张成空间的维数；替换定理是 [[ALG-THM-022]] 行秩等于列秩的证明工具。
- 典型应用见 [[ALG-EX-032]]；在组合数学中，线性无关组的“交换性质”正是拟阵公理的来源。

## 链接

- 前置：[[ALG-DEF-018]]、[[ALG-DEF-019]]；后续：[[ALG-THM-022]]、[[ALG-DEF-020]]
- 例题：[[ALG-EX-032]] 线性相关性与替换定理应用

## 跨专业应用

- **线性规划**：单纯形法从一个基本可行解出发，每次用非基变量替换一个基变量，保持约束方程组的解不变并改善目标函数；换基操作正是替换定理所允许的交换过程。
- **组合优化**：线性拟阵的独立集满足交换公理，替换定理给出线性独立的交换性质，是拟阵贪心算法正确性的代数基础。
