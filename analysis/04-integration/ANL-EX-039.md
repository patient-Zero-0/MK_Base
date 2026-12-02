---
title: "变限积分与 Newton–Leibniz 公式的相互印证"
type: example
id: ANL-EX-039
subject: analysis
chapter: 04-integration
tags:
  - 积分
  - 变限积分
  - Newton-Leibniz
  - 微积分基本定理
depends:
  - ANL-DEF-026
  - ANL-DEF-028
  - ANL-THM-018
  - ANL-THM-022
  - ANL-THM-029
  - ANL-THM-031
  - ANL-THM-032
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §9.5 例题（综合改编）"
difficulty: 3
illustrates:
  - ANL-THM-031
  - ANL-THM-032
related:
  - ANL-PROB-019
  - ANL-EX-011
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. 设 $F(x)=\displaystyle\int_x^{2x}\frac{dt}{t}$（$x>0$）。先用变限积分求导证明 $F$ 为常数，再用 Newton–Leibniz 公式求出这个常数。
2. 设 $f$ 连续，求 $\dfrac{d}{dx}\displaystyle\int_{\sin x}^{\cos x}f(t)\,dt$。
3. 利用 Newton–Leibniz 公式计算 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{1}{n+k}$。

## 分析

- 第 1 题展示 [[ANL-THM-031]] 与 [[ANL-THM-032]] 的"两条路线"：求导路线证明 $F'=0$，故 $F$ 为常数；Newton–Leibniz 路线用原函数 $\ln t$ 直接算出常数。两路结论一致，正是微积分基本定理的相互印证。
- 第 2 题上下限都是函数，先用区间可加性拆成两个变上限积分，再用 [[ANL-THM-031]] 与链式法则（[[ANL-THM-018]]），注意符号。
- 第 3 题把和式改写成 Riemann 和 $\frac1n\sum f(k/n)$，离散求和化为连续积分，最后由 Newton–Leibniz 公式求值。

## 证明 / 解答

### 第 1 问

**解：** 取拆分点 $a=1$，由区间可加性（[[ANL-THM-029]]），
$$
F(x)=\int_x^{2x}\frac{dt}{t}=\int_1^{2x}\frac{dt}{t}-\int_1^x\frac{dt}{t}.
$$
$1/t$ 在 $(0,+\infty)$ 上连续，由 [[ANL-THM-031]] 与链式法则（[[ANL-THM-018]]），
$$
F'(x)=\frac{1}{2x}\cdot2-\frac1x\cdot1=0,\quad x>0.
$$
由 Lagrange 中值定理（[[ANL-THM-022]]），导数恒为零的 $F$ 为常数。再由 [[ANL-THM-032]]，取原函数 $\ln t$：
$$
F(x)=\ln(2x)-\ln x=\ln2.
$$
两条路线结论一致，常数为 $\ln2$。$\blacksquare$

### 第 2 问

**解：** 取任意常数 $c$，由区间可加性拆成两段，再用 [[ANL-THM-031]] 与链式法则（[[ANL-THM-018]]）：
$$
\frac{d}{dx}\int_{\sin x}^{\cos x}f(t)\,dt=f(\cos x)\cdot(-\sin x)-f(\sin x)\cdot\cos x. \quad\blacksquare
$$

### 第 3 问

**解：** 取 $f(t)=\dfrac{1}{1+t}$，它在 $[0,1]$ 上连续。取等距分割与右端点标记，Riemann 和为
$$
S_n=\sum_{k=1}^n f\left(\frac kn\right)\frac1n=\sum_{k=1}^n\frac{1}{n+k}.
$$
由 [[ANL-DEF-026]]，$S_n\to\displaystyle\int_0^1\frac{dt}{1+t}$；再由 [[ANL-THM-032]]，
$$
\int_0^1\frac{dt}{1+t}=\ln(1+t)\Big|_0^1=\ln2.
$$
故 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{1}{n+k}=\ln2$。$\blacksquare$

## 关键技巧

- **拆变限**：$\displaystyle\int_{u(x)}^{v(x)}f=\int_c^{v(x)}f-\int_c^{u(x)}f$，复合上下限要用链式法则，注意减号与符号方向。
- **证明常数的两条路**：导数恒为零加区间连通，或用 Newton–Leibniz 直接算函数值。
- **Riemann 和识别**：提出因子 $\frac1n$，凑成 $\frac1n\sum f(k/n)$ 的形式。
- **Newton–Leibniz 的前提**：被积函数可积且存在原函数；实际计算时通常验证其在闭区间上连续，并避免跨越无定义点。

## 变式

- **变式 1**：求 $F(x)=\displaystyle\int_x^{ex}\frac{dt}{t}$（$x>0$），验证它同样为常数。
- **变式 2**：设 $f$ 连续且对一切 $x$ 有 $\displaystyle\int_0^x f(t)\,dt=0$，证明 $f\equiv0$（提示：两边求导，用 [[ANL-THM-031]]）。
- **变式 3**：计算 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{1}{n+2k}$（提示：化为 $\displaystyle\int_0^1\frac{dx}{1+2x}$，结果为 $\dfrac{\ln3}{2}$）。
- **变式 4**：设 $f$ 连续，$G(x)=\displaystyle\int_0^x(x-t)f(t)\,dt$，求 $G'$ 与 $G''$（提示：先把 $x$ 提出积分号）。

## 链接

- 演示定理：[[ANL-THM-031]] 变限积分的连续性与可微性、[[ANL-THM-032]] Newton–Leibniz 公式
- 前置概念：[[ANL-DEF-026]] Riemann 可积、[[ANL-DEF-028]] 原函数、[[ANL-THM-018]] 链式法则、[[ANL-THM-022]] Lagrange 中值定理、[[ANL-THM-029]] 积分基本性质
- 相关练习：[[ANL-EX-011]] 用定义计算定积分、[[ANL-PROB-019]] 变限积分求导综合
