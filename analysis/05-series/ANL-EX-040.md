---
title: "级数收敛必要条件与 Cauchy 准则的运用"
type: example
id: ANL-EX-040
subject: analysis
chapter: 05-series
tags:
  - 级数
  - Cauchy 准则
  - 必要条件
  - 调和级数
depends:
  - ANL-DEF-033
  - ANL-THM-007
  - ANL-THM-036
  - ANL-THM-037
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §12.1 例题（综合改编）"
difficulty: 3
illustrates:
  - ANL-THM-036
  - ANL-THM-037
related:
  - ANL-EX-016
  - ANL-PROB-020
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. 用 Cauchy 收敛准则证明交错调和级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ 收敛（不使用 Leibniz 判别法）。
2. 用 Cauchy 收敛准则证明调和级数 $\displaystyle\sum_{n=1}^{\infty}\frac1n$ 发散。
3. 判断级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^n\frac{n}{n+1}$ 的敛散性，并用收敛的必要条件说明理由。
4. 用 Cauchy 收敛准则证明 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}$ 收敛。

## 分析

- [[ANL-THM-036]]（通项趋于零）只是收敛的必要条件：它只能用于判发散，不能用于证明收敛。第 3 题就是它的典型用法。
- [[ANL-THM-037]]（Cauchy 准则）是充要条件，要控制"任意靠后的连续项段和"：正面证明收敛，要给一个与 $m$ 无关、只依赖 $n$ 的统一上界；否定收敛，要构造项段和的下界。第 1、4 题属于前者，第 2 题属于后者。
- 交错项先用估计：若 $b_k$ 单调递减趋于零，则任意项段 $\displaystyle\sum_{k=n+1}^{m}(-1)^{k-1}b_k$ 的绝对值不超过 $b_{n+1}$。

## 证明 / 解答

### 第 1 问

**解：** 设 $b_k=\dfrac1k$，它单调递减且趋于 $0$。对 $m>n$，项段和是交错和，其部分和总在相邻两个部分和之间摆动，故项段和落在 $0$ 与 $(-1)^n b_{n+1}$ 之间，绝对值不超过
$$
b_{n+1}=\frac{1}{n+1}.
$$
任给 $\varepsilon>0$，取 $N>\dfrac1\varepsilon$。当 $m>n>N$ 时，
$$
\left|\sum_{k=n+1}^{m}\frac{(-1)^{k-1}}{k}\right|\le\frac{1}{n+1}<\varepsilon.
$$
由 [[ANL-THM-037]] Cauchy 收敛准则，级数收敛。$\blacksquare$

### 第 2 问

**解：** 任给 $N$，取 $n=N$、$m=2N$，则
$$
\sum_{k=N+1}^{2N}\frac1k\ge N\cdot\frac{1}{2N}=\frac12.
$$
取 $\varepsilon_0=\dfrac12$，则对任意 $N$ 都存在 $m>n>N$ 使项段和不小于 $\varepsilon_0$，Cauchy 条件不成立。由 [[ANL-THM-037]] 的逆否命题，调和级数发散。$\blacksquare$

### 第 3 问

**解：** 通项 $a_n=(-1)^n\dfrac{n}{n+1}$ 满足 $|a_n|=\dfrac{n}{n+1}\to1$，故 $a_n$ 不趋于 $0$。若级数收敛，由 [[ANL-THM-036]] 应有 $a_n\to0$，矛盾。故级数发散。$\blacksquare$

### 第 4 问

**解：** 对 $m>n$，用裂项放缩：
$$
\sum_{k=n+1}^{m}\frac{1}{k^2}\le\sum_{k=n+1}^{m}\frac{1}{k(k-1)}=\sum_{k=n+1}^{m}\left(\frac{1}{k-1}-\frac1k\right)=\frac1n-\frac1m<\frac1n.
$$
任给 $\varepsilon>0$，取 $N>\dfrac1\varepsilon$。当 $m>n>N$ 时项段和小于 $\varepsilon$，由 [[ANL-THM-037]] Cauchy 准则，级数收敛。$\blacksquare$

## 关键技巧

- **必要条件只用于判发散**：先看通项是否趋于零，不趋于零就直接判发散，这是最省力的第一道筛子。
- **Cauchy 准则的双向用法**：证明收敛给项段和的上界；证明发散构造项段和的下界（如取 $m=2n$）。
- **交错项段和估计**：单调递减的交错项，其任意项段和的绝对值不超过首项的绝对值。
- **裂项放缩**：$\dfrac{1}{k^2}\le\dfrac{1}{k(k-1)}$ 把求和变成望远镜，是估计级数尾部的标准手段。

## 变式

- **变式 1**：用 Cauchy 准则证明 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{\sqrt n}$ 收敛（提示：项段和不超过 $\dfrac{1}{\sqrt{n+1}}$）。
- **变式 2**：对 $p>1$，证明 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^p}$ 收敛。$p\ge2$ 时可用裂项放缩；$1<p<2$ 时可借助积分判别法（[[ANL-THM-041]]）。
- **变式 3**：举例说明"通项趋于零"不是收敛的充分条件，并据此说明 [[ANL-THM-036]] 不能用于证明收敛。

## 链接

- 演示定理：[[ANL-THM-036]] 收敛的必要条件、[[ANL-THM-037]] 级数的 Cauchy 收敛准则
- 前置概念：[[ANL-DEF-033]] 级数的收敛与发散、[[ANL-THM-007]] 数列的 Cauchy 收敛准则
- 相关条目：[[ANL-EX-016]] 调和级数发散与 p-级数、[[ANL-PROB-020]] 数项级数敛散综合判定
