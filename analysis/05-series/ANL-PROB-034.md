---
title: "数项级数敛散性综合判定"
type: problem
id: ANL-PROB-034
subject: analysis
chapter: 05-series
tags:
  - 数项级数
  - 收敛判别
  - 交错级数
  - 积分判别法
depends:
  - ANL-THM-038
  - ANL-THM-039
  - ANL-THM-040
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §6.2–§6.4"
difficulty: 4
related:
  - ANL-THM-041
  - ANL-THM-042
tests:
  - ANL-THM-038
  - ANL-THM-039
  - ANL-THM-040
  - ANL-THM-041
  - ANL-THM-042
---

## 题目

判断下列级数的敛散性（若收敛，说明是绝对收敛还是条件收敛）：

1. $\displaystyle\sum_{n=1}^{\infty}\frac{n!}{n^n}$；
2. $\displaystyle\sum_{n=2}^{\infty}\frac{1}{n(\ln n)^p}$（$p>0$ 为参数）；
3. $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{\sqrt{n}}$；
4. $\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}{n^2}$。

## 提示

<details><summary>点击展开提示</summary>

第 1 题比值判别法；第 2 题积分判别法，对 $p$ 分类；第 3 题 Leibniz 判别法并讨论绝对收敛；第 4 题先取绝对值，与 $p=2$ 的 $p$-级数比较。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 题。**

设 $a_n=\dfrac{n!}{n^n}>0$。由比值判别法（[[ANL-THM-039]]），
$$
\frac{a_{n+1}}{a_n}
=\frac{(n+1)!}{(n+1)^{n+1}}\cdot\frac{n^n}{n!}
=\frac{n^n}{(n+1)^n}
=\left(\frac{n}{n+1}\right)^n
=\left(1+\frac1n\right)^{-n}\longrightarrow \frac1e<1.
$$
故级数 **收敛**。由于各项为正，收敛即绝对收敛。

**第 2 题。**

令 $f(x)=\dfrac{1}{x(\ln x)^p}$，$x\ge 2$。当 $x>2$ 时 $f$ 单调递减且趋于 $0$，由积分判别法（[[ANL-THM-041]]）级数与
$$
\int_2^{\infty}\frac{dx}{x(\ln x)^p}
$$
同敛散。令 $u=\ln x$，则 $du=dx/x$，积分化为
$$
\int_{\ln 2}^{\infty}\frac{du}{u^p}.
$$
当 $p>1$ 时收敛，当 $0<p\le 1$ 时发散。故原级数在 $p>1$ 时 **收敛**，在 $0<p\le1$ 时 **发散**。

**第 3 题。**

$\dfrac{1}{\sqrt n}$ 单调递减且趋于 $0$，由交错级数的 Leibniz 判别法（[[ANL-THM-042]]），级数
$$
\sum_{n=1}^{\infty}\frac{(-1)^n}{\sqrt n}
$$
收敛。但取绝对值后得到 $\sum 1/\sqrt n$，这是 $p=1/2\le1$ 的 $p$-级数，发散。故原级数 **条件收敛**。

**第 4 题。**

由 $|\sin n|\le 1$，有
$$
\left|\frac{\sin n}{n^2}\right|\le \frac1{n^2}.
$$
而 $\sum 1/n^2$ 是 $p=2>1$ 的 $p$-级数，收敛。由比较判别法（[[ANL-THM-038]]），
$$
\sum_{n=1}^{\infty}\left|\frac{\sin n}{n^2}\right|
$$
收敛，故原级数 **绝对收敛**。$\blacksquare$

</details>

## 考察点

- 比值判别法、积分判别法、Leibniz 判别法与比较判别法的选择；
- 含参数级数的分类讨论；
- 绝对收敛与条件收敛的区分；
- 有界振荡因子与 $p$-级数比较的放缩技巧。

## 链接

- 正项级数比较判别法：[[ANL-THM-038]]
- 比值判别法：[[ANL-THM-039]]
- 根值判别法：[[ANL-THM-040]]
- 积分判别法：[[ANL-THM-041]]
- 交错级数判别法：[[ANL-THM-042]]
