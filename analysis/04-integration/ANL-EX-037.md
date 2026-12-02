---
title: "Riemann 可积判定的综合应用：三类典型函数"
type: example
id: ANL-EX-037
subject: analysis
chapter: 04-integration
tags:
  - 积分
  - 可积性
  - Darboux 准则
  - 连续
  - 单调
depends:
  - ANL-DEF-025
  - ANL-DEF-026
  - ANL-DEF-027
  - ANL-THM-015
  - ANL-THM-026
  - ANL-THM-027
  - ANL-THM-028
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §9.2–§9.3 例题（综合改编）"
difficulty: 4
illustrates:
  - ANL-THM-026
  - ANL-THM-027
  - ANL-THM-028
related:
  - ANL-EX-011
  - ANL-PROB-015
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

判断下列函数在指定闭区间上是否 Riemann 可积，并分别指出所用的判别依据：

1. $f(x) = \sin\dfrac1x$（$x \in (0,1]$），$f(0)=0$，在 $[0,1]$ 上；
2. $g(x) = x^2\sin\dfrac1x$（$x \in (0,1]$），$g(0)=0$，在 $[0,1]$ 上；
3. $h(x)=x$（$0 \le x < \frac12$），$h(x)=x+1$（$\frac12 \le x \le 1$），在 $[0,1]$ 上。

## 分析

三问分别让"连续"或"单调"失效，逼我们换判据：第 1 题在 $0$ 处无极限且不单调，只能用 [[ANL-THM-026]] Darboux 准则，把坏点 $0$ 用短区间隔离；第 2 题补上 $x^2$ 因子后整体连续，用 [[ANL-THM-027]]；第 3 题有跳跃但单调，用 [[ANL-THM-028]]。关键是把振幅加权和 $\sum\omega_i\Delta x_i$ 压小，而不是要求逐点振幅都小。

## 证明 / 解答

### 第 1 题

**解：** 任给 $\varepsilon>0$，取 $\delta=\min\left(1,\frac\varepsilon8\right)$。$f$ 在闭区间 $[\delta,1]$ 上连续，由 [[ANL-THM-015]] Cantor 定理一致连续，故存在 $\eta>0$，使该区间上 $|x-y|<\eta$ 时 $|f(x)-f(y)|<\frac\varepsilon2$。

取分割 $P$ 含端点 $0,\delta$，且 $[\delta,1]$ 上各子区间长度小于 $\min(\delta,\eta)$。则：$[0,\delta]$ 上振幅不超过 $2$，贡献至多 $2\delta\le\frac\varepsilon4$；其余子区间振幅小于 $\frac\varepsilon2$，总贡献小于 $\frac\varepsilon2$。于是
$$
U(f,P)-L(f,P)<\frac\varepsilon4+\frac\varepsilon2<\varepsilon.
$$
由 [[ANL-THM-026]]，$f$ 在 $[0,1]$ 上 Riemann 可积。（$f$ 在 $0$ 处无极限，故 [[ANL-THM-027]] 不适用。）

### 第 2 题

**解：** 当 $x\ne0$ 时 $g$ 由连续函数复合而成，连续。当 $x=0$ 时
$$
|g(x)-g(0)|=\left|x^2\sin\frac1x\right|\le x^2\to0,
$$
故 $g$ 在 $0$ 处连续。于是 $g\in C[0,1]$，由 [[ANL-THM-027]]，$g$ 在 $[0,1]$ 上 Riemann 可积。

### 第 3 题

**解：** $h$ 在 $[0,1]$ 上单调递增。对任意分割，子区间 $[x_{i-1},x_i]$ 上振幅 $\omega_i=h(x_i)-h(x_{i-1})$（跨越跳跃点时仍成立），故 $\sum_{i=1}^n\omega_i=h(1)-h(0)=2$。取 $\|P\|<\frac\varepsilon2$，则
$$
U(h,P)-L(h,P)=\sum_{i=1}^n\omega_i\Delta x_i\le\|P\|\sum_{i=1}^n\omega_i<\varepsilon.
$$
由 [[ANL-THM-026]]，$h$ Riemann 可积（与 [[ANL-THM-028]] 的结论一致）。$\blacksquare$

## 关键技巧

- **优先检查充分条件**：连续性与单调性最容易验证；两者都失效时，才退回 Darboux 准则。
- **隔离坏点**：有限个不连续点用长度任意小的区间包住，其振幅贡献被区间长度压住；剩下部分是闭区间，可用一致连续。
- **望远镜求和**：单调函数的 $\sum\omega_i=h(b)-h(a)$ 与分割无关，只需把分割加细。

## 变式

- **变式 1**：把第 1 题中 $f(0)=0$ 改为 $f(0)=1$，可积性与积分值是否改变？
- **变式 2**：设 $f(x)=\frac1q$（$x=\frac pq$ 为既约有理数），$f(x)=0$（$x$ 为无理数）。证明 $f$ 在 $[0,1]$ 上可积，并说明它既不连续也不单调，从而上述判据都只是充分条件。
- **变式 3**：证明"闭区间上仅有限多个不连续点的有界函数可积"，并用它重新判定第 1 题。

## 链接

- 演示判据：[[ANL-THM-026]]、[[ANL-THM-027]]、[[ANL-THM-028]]
- 前置概念：[[ANL-DEF-026]] Riemann 可积、[[ANL-DEF-027]] 振幅、[[ANL-THM-015]] Cantor 定理
- 相关练习：[[ANL-EX-011]]、[[ANL-PROB-015]]
