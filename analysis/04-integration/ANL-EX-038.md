---
title: "积分中值定理的开区间加强及其反例"
type: example
id: ANL-EX-038
subject: analysis
chapter: 04-integration
tags:
  - 积分
  - 中值定理
  - 平均值
  - 区间可加性
depends:
  - ANL-DEF-012
  - ANL-DEF-026
  - ANL-THM-013
  - ANL-THM-014
  - ANL-THM-029
  - ANL-THM-030
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §9.4–§9.5 例题（综合改编）"
difficulty: 3
illustrates:
  - ANL-THM-029
  - ANL-THM-030
related:
  - ANL-PROB-018
  - ANL-THM-031
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $f$ 在 $[a,b]$ 上连续，记积分平均值 $A=\dfrac{1}{b-a}\displaystyle\int_a^b f(x)\,dx$。

1. 证明存在 $\xi\in[a,b]$ 使 $f(\xi)=A$，即 $\displaystyle\int_a^b f=f(\xi)(b-a)$。
2. 进一步证明：可把中值点取在开区间 $(a,b)$ 内（$f$ 为常数时任取内点均可）。
3. 构造 $[0,1]$ 上的可积函数 $g$，使对任意 $\xi\in[0,1]$ 都有 $\displaystyle\int_0^1 g\ne g(\xi)$，以此说明第 2 问中"连续"不能去掉。

## 分析

- 第 1 问就是 [[ANL-THM-030]]：用最值定理把 $A$ 夹在最小值与最大值之间，再用介值定理把 $A$ 实现为某个函数值。
- 第 2 问要排除"中值点只在端点"的情况。$f$ 非常数时 $A$ 严格介于最值之间；若 $f-A$ 在 $(a,b)$ 内没有零点，连续性会迫使它保持定号，再用 [[ANL-THM-029]] 的单调性在某个小区间上积出正面积，与 $\displaystyle\int_a^b(f-A)=0$ 矛盾。
- 第 3 问取阶梯函数：它的值域只有两个数，积分平均却夹在中间，于是任何函数值都取不到这个平均值。

## 证明 / 解答

### 第 1 问

**解：** 由 $f$ 在闭区间上连续与 [[ANL-THM-014]] 最值定理，$f$ 取到最小值 $m$、最大值 $M$。由 [[ANL-THM-029]] 性质 5，
$$
m(b-a)\le\int_a^b f\le M(b-a),
$$
即 $m\le A\le M$。由 [[ANL-THM-013]] 介值定理，存在 $\xi\in[a,b]$ 使 $f(\xi)=A$，即 $\displaystyle\int_a^b f=f(\xi)(b-a)$。$\blacksquare$

### 第 2 问

**解：** 若 $f$ 恒为常数 $c$，则 $A=c$，任取 $\xi\in(a,b)$ 都有 $f(\xi)=A$。

设 $f$ 非常数。先说明 $m<A<M$：若 $A=m$，则 $\displaystyle\int_a^b(f-m)=0$，而 $f-m\ge0$ 连续且不恒为零，矛盾（否则 $f$ 恒等于 $m$）；$A=M$ 同理。

反设 $(a,b)$ 内没有满足 $f(\xi)=A$ 的点。则 $f-A$ 在 $(a,b)$ 上连续且处处非零，由连通性保持定号，不妨设 $f-A>0$。取 $c\in(a,b)$，由连续性存在 $h>0$ 使 $[c-h,c+h]\subset(a,b)$，且该小区间上 $f-A\ge\dfrac{f(c)-A}{2}>0$。由 [[ANL-THM-029]] 的单调性与区间可加性，
$$
\int_a^b(f-A)\ge\int_{c-h}^{c+h}(f-A)\ge 2h\cdot\frac{f(c)-A}{2}>0,
$$
与 $\displaystyle\int_a^b(f-A)=0$ 矛盾。故存在 $\xi\in(a,b)$ 使 $f(\xi)=A$。$\blacksquare$

### 第 3 问

**解：** 取
$$
g(x)=0\ (0\le x<\tfrac12),\qquad g(x)=1\ (\tfrac12\le x\le1).
$$
$g$ 单调有界，由 [[ANL-THM-028]] 可积，且 $\displaystyle\int_0^1 g=\frac12$。但 $g$ 只取 $0$ 与 $1$，故对任意 $\xi\in[0,1]$ 都有 $g(\xi)\ne\frac12$，即 $\displaystyle\int_0^1 g\ne g(\xi)(1-0)$。所以不存在符合第 2 问结论的中值点，连续性不可去掉。$\blacksquare$

## 关键技巧

- **积分中值定理三步**：最值定理给出 $m\le A\le M$，积分性质确认 $A$ 是平均值，介值定理把 $A$ 落到函数值上。
- **开区间加强的核心**：非常数时 $A$ 严格居于最值之间；若 $f-A$ 在内部不变号则积分为正，导出矛盾。
- **连续加连通推出定号**：区间上连续且处处非零的函数保持固定符号，这是分析中反复使用的技巧。
- **反例构造**：选值域离散的阶梯函数，最直接地破坏"取到平均值"。

## 变式

- **变式 1**：设 $f$ 在 $[a,b]$ 上连续且 $\displaystyle\int_a^b f=0$，证明 $f$ 在 $(a,b)$ 内有零点。
- **变式 2**：设 $f$ 连续，$g$ 在 $[a,b]$ 上可积、非负且 $\displaystyle\int_a^b g>0$。证明存在 $\xi\in[a,b]$ 使 $\displaystyle\int_a^b fg=f(\xi)\int_a^b g$；并讨论何时能把 $\xi$ 取进 $(a,b)$。
- **变式 3**：若只假设 $f$ 在 $[a,b]$ 上可积（不连续），第 1 问的结论是否仍成立？请给出反例或证明。

## 链接

- 演示定理：[[ANL-THM-029]] 积分基本性质、[[ANL-THM-030]] 积分中值定理
- 前置概念：[[ANL-DEF-012]] 函数连续、[[ANL-DEF-026]] Riemann 可积、[[ANL-THM-013]] 介值定理、[[ANL-THM-014]] 最值定理
- 后续使用：[[ANL-THM-031]] 变限积分可微性（其证明使用积分中值定理）、[[ANL-PROB-018]] 积分中值定理的估计与极限应用
