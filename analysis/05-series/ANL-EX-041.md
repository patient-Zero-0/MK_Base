---
title: "交错级数与 Abel–Dirichlet、Weierstrass 判别法的选择"
type: example
id: ANL-EX-041
subject: analysis
chapter: 05-series
tags:
  - 级数
  - Leibniz
  - Dirichlet
  - Abel
  - Weierstrass
depends:
  - ANL-DEF-033
  - ANL-DEF-034
  - ANL-DEF-036
  - ANL-THM-037
  - ANL-THM-042
  - ANL-THM-043
  - ANL-THM-044
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §12.3、§13.1 例题（综合改编）"
difficulty: 4
illustrates:
  - ANL-THM-042
  - ANL-THM-043
  - ANL-THM-044
related:
  - ANL-PROB-022
  - ANL-EX-040
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. 判断交错级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{\sqrt n}$ 的敛散性，并用 Leibniz 判别法估计"用前 $100$ 项近似"时余项的绝对值上界。
2. 证明级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1+1/n}{n}$ 收敛。
3. 证明对任意实数 $x$，级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin(nx)}{n}$ 收敛。
4. 证明函数项级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\cos(nx)}{n^2}$ 在 $\mathbb{R}$ 上一致收敛，并说明其和函数连续。

## 分析

按通项结构选工具：交错且单调趋零，用 Leibniz 判别法（[[ANL-THM-042]]）；收敛级数乘单调有界因子用 Abel，部分和有界的振荡因子乘单调趋零因子用 Dirichlet（[[ANL-THM-043]]）；函数项级数用 Weierstrass（[[ANL-THM-044]]）。第 2 题把 $1+1/n$ 看成乘在收敛级数上的单调有界因子；第 3 题中 $\sin(nx)$ 不收敛但部分和一致有界；第 4 题用与 $x$ 无关的 $1/n^2$ 逐项控制。

## 证明 / 解答

### 第 1 问

**解：** 设 $b_n=\dfrac{1}{\sqrt n}$，则 $b_n\ge0$、单调递减且趋于 $0$。由 [[ANL-THM-042]] Leibniz 判别法，级数收敛。余项估计为
$$
|S-S_{100}|\le b_{101}=\frac{1}{\sqrt{101}}<\frac{1}{10},
$$
即用前 $100$ 项近似时误差小于 $0.1$。$\blacksquare$

### 第 2 问

**解：** 令 $a_n=\dfrac{(-1)^{n-1}}{n}$、$b_n=1+\dfrac1n$。级数 $\sum a_n$ 是交错调和级数，由 [[ANL-THM-042]] 收敛；数列 $\{b_n\}$ 单调递减且有界（$1<b_n\le2$）。由 [[ANL-THM-043]] Abel 判别法，$\displaystyle\sum_{n=1}^{\infty}a_nb_n$ 收敛。$\blacksquare$

### 第 3 问

**解：** 若 $x=2k\pi$（$k\in\mathbb{Z}$），则各项为零，级数收敛。以下设 $\sin\dfrac x2\ne0$。由积化和差公式，
$$
2\sin\frac x2\sum_{k=1}^{n}\sin(kx)=\sum_{k=1}^{n}\left[\cos\left(k-\frac12\right)x-\cos\left(k+\frac12\right)x\right]=\cos\frac x2-\cos\left(n+\frac12\right)x.
$$
于是部分和 $A_n=\displaystyle\sum_{k=1}^{n}\sin(kx)$ 满足
$$
|A_n|\le\frac{1}{\left|\sin\frac x2\right|},
$$
界只依赖 $x$，与 $n$ 无关。又 $b_n=\dfrac1n$ 单调递减趋于 $0$，由 [[ANL-THM-043]] Dirichlet 判别法，$\displaystyle\sum_{n=1}^{\infty}\frac{\sin(nx)}{n}$ 收敛。$\blacksquare$

### 第 4 问

**解：** 对一切 $x\in\mathbb{R}$ 与 $n\ge1$，
$$
\left|\frac{\cos(nx)}{n^2}\right|\le\frac{1}{n^2}=:M_n,
$$
而 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}$ 收敛（参见 [[ANL-EX-016]]）。由 [[ANL-THM-044]] Weierstrass 判别法，级数在 $\mathbb{R}$ 上一致收敛。每项连续，而一致收敛保持连续性（[[ANL-THM-045]]），故和函数连续。$\blacksquare$

## 关键技巧

- **先看结构再选判别法**：交错用 Leibniz；振荡因子乘单调因子用 Dirichlet 或 Abel；函数项级数找统一数值控制用 Weierstrass。
- **三角和的部分和估计**：用 $2\sin\frac x2$ 乘出望远镜求和，得到 $|A_n|\le\dfrac{1}{|\sin(x/2)|}$。
- **Leibniz 余项界**：误差不超过第一个被舍弃项，即 $|S-S_n|\le b_{n+1}$。
- **Abel 归约**：$b_n$ 单调有界时令 $c_n=b_n-b$（$b=\lim b_n$），则 $c_n$ 单调趋零，可化为 Dirichlet 情形。

## 变式

- **变式 1**：对 $p>0$，用 Leibniz 判别法证明 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^p}$ 收敛，并指出何时绝对收敛。
- **变式 2**：证明 $\displaystyle\sum_{n=1}^{\infty}\frac{\cos(nx)}{n}$ 在 $x$ 不是 $2\pi$ 整数倍时收敛，并说明 $x=0$ 时发散。
- **变式 3**：判断 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin(nx)}{n^2}$ 在 $\mathbb{R}$ 上是否一致收敛。

## 链接

- 演示定理：[[ANL-THM-042]]、[[ANL-THM-043]]、[[ANL-THM-044]]
- 前置概念：[[ANL-DEF-033]]、[[ANL-DEF-034]]、[[ANL-DEF-036]]、[[ANL-THM-037]]
- 相关条目：[[ANL-EX-040]]、[[ANL-PROB-022]]、[[ANL-THM-045]]
