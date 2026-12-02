---
title: "直和判定与构造"
type: problem
id: ALG-PROB-015
subject: algebra
chapter: 04-linear-spaces
tags:
  - 直和
  - 判定
  - 构造
depends:
  - ALG-DEF-029
  - ALG-THM-030
  - ALG-THM-031
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.5 习题"
difficulty: 4
tests:
  - ALG-THM-030
  - ALG-THM-031
related:
  - ALG-EX-036
  - ALG-PROB-014
  - ALG-PROB-024
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. 设 $V = \mathbb{R}^3$，$U = \{(x,y,0) \mid x, y \in \mathbb{R}\}$，$W = \{(0,y,z) \mid y, z \in \mathbb{R}\}$。判断 $V = U + W$ 是否为直和。
2. 设 $V = \mathbb{R}^3$，$U = \{(x,y,0) \mid x, y \in \mathbb{R}\}$，$W = \{(0,0,z) \mid z \in \mathbb{R}\}$。证明 $V = U \oplus W$。
3. 在 $\mathbb{R}^4$ 中构造两个子空间 $W_1, W_2$，使 $\mathbb{R}^4 = W_1 \oplus W_2$，但该分解不是坐标轴分解。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：先算和、再算交；和等于全空间与直和不同。
- 第 2 问：由 $(x,y,0) = (0,0,z)$ 解出交为零，再用 [[ALG-THM-031]]。
- 第 3 问：在坐标平面上取和向量与差向量作基。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 对任意 $(a,b,c) \in \mathbb{R}^3$，有 $(a,b,c) = (a,0,0) + (0,b,c) \in U + W$，故 $U + W = \mathbb{R}^3$。但 $(0,1,0)$ 同时属于 $U$ 与 $W$，故 $U \cap W \neq \{0\}$。所以 $U + W$ 不是直和，尽管它等于 $V$。

**第 2 问。** 若 $(x,y,0) = (0,0,z) \in W$，则 $x = y = z = 0$，故 $U \cap W = \{0\}$。又对任意 $(a,b,c)$，有 $(a,b,c) = (a,b,0) + (0,0,c) \in U + W$，故 $U + W = V$。由 [[ALG-THM-031]] 即得 $V = U \oplus W$。

**第 3 问。** 令
$$
W_1 = \operatorname{span}\{(1,1,0,0),(0,0,1,1)\}, \qquad W_2 = \operatorname{span}\{(1,-1,0,0),(0,0,1,-1)\}.
$$
两组基向量线性无关，故 $\dim W_1 = \dim W_2 = 2$。设 $w \in W_1 \cap W_2$，则有 $a,b,c,d$ 使
$$
a(1,1,0,0) + b(0,0,1,1) = c(1,-1,0,0) + d(0,0,1,-1).
$$
比较分量得 $a = c$、$a = -c$、$b = d$、$b = -d$，于是 $a = b = c = d = 0$，即 $W_1 \cap W_2 = \{0\}$。由维数公式（[[ALG-THM-030]]），$\dim(W_1 + W_2) = 2 + 2 - 0 = 4 = \dim \mathbb{R}^4$，故 $\mathbb{R}^4 = W_1 \oplus W_2$。

这不是坐标轴分解：$W_1$ 中向量形如 $(a,a,b,b)$，$W_2$ 中向量形如 $(c,-c,d,-d)$，都不含坐标轴。

$\blacksquare$

</details>

## 考察点

- [[ALG-THM-031]] 直和的等价判定
- [[ALG-DEF-029]] 子空间的和与直和
- “和等于全空间”与“直和”的区别
- 分量方程验证与构造

## 链接

- 前置：[[ALG-DEF-029]] 子空间的和与直和、[[ALG-THM-030]] 维数公式
- 相关例题：[[ALG-EX-036]]
- 相关习题：[[ALG-PROB-014]] 维数公式应用、[[ALG-PROB-024]] 维数公式与直和综合
