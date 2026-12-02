---
title: "正项级数比值、根值与积分判别法的分工"
type: problem
id: ANL-PROB-033
subject: analysis
chapter: 05-series
tags:
  - 级数
  - 正项级数
  - 比值判别法
  - 根值判别法
  - 积分判别法
depends:
  - ANL-DEF-033
  - ANL-THM-036
  - ANL-THM-038
  - ANL-THM-039
  - ANL-THM-040
  - ANL-THM-041
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §12.2 习题（综合改编）"
difficulty: 4
tests:
  - ANL-THM-039
  - ANL-THM-040
  - ANL-THM-041
related:
  - ANL-EX-018
  - ANL-EX-016
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. 用比值判别法判断级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(n!)^2}{(2n)!}$ 的敛散性。
2. 讨论实数 $\alpha$ 时级数 $\displaystyle\sum_{n=1}^{\infty}\left(\frac{n+1}{2n+1}\right)^{\alpha n}$ 的敛散性。
3. 用积分判别法判定级数 $\displaystyle\sum_{n=2}^{\infty}\frac{1}{n(\ln n)^p}$（$p\in\mathbb{R}$）的敛散性。
4. 构造正项级数 $\{a_n\}$，使相邻项比值的极限不存在，但 $\displaystyle\lim_{n\to\infty}\sqrt[n]{a_n}=\frac12$，说明根值判别法强于比值判别法。

## 提示

<details><summary>点击展开提示</summary>

- **第 1 题**：写出相邻项之比并约去阶乘：$(2n+2)!=(2n+2)(2n+1)(2n)!$。
- **第 2 题**：开 $n$ 次方后底数趋于 $\frac12$；按 $\alpha$ 讨论，$\alpha=0$ 时改用必要条件。
- **第 3 题**：取 $f(x)=\dfrac{1}{x(\ln x)^p}$，验证 $f$ 最终非负递减，再换元 $u=\ln x$。
- **第 4 题**：取 $a_n=2^{-n+(-1)^n}$，用奇偶子列看比值，再算 $n$ 次根。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

### 第 1 题

**解：** 记 $a_n=\dfrac{(n!)^2}{(2n)!}>0$，则
$$
\frac{a_{n+1}}{a_n}=\frac{(n+1)^2}{(2n+2)(2n+1)}=\frac{n+1}{2(2n+1)}\to\frac14<1,
$$
由 [[ANL-THM-039]]，级数收敛。$\blacksquare$

### 第 2 题

**解：** 记 $a_n=\left(\dfrac{n+1}{2n+1}\right)^{\alpha n}>0$，则 $\sqrt[n]{a_n}\to 2^{-\alpha}$。若 $\alpha>0$，则 $2^{-\alpha}<1$，由 [[ANL-THM-040]] 级数收敛；若 $\alpha=0$，则 $a_n=1$，通项不趋于 $0$，由 [[ANL-THM-036]] 发散；若 $\alpha<0$，则 $2^{-\alpha}>1$，发散。故级数当且仅当 $\alpha>0$ 时收敛。$\blacksquare$

### 第 3 题

**解：** 取 $f(x)=\dfrac{1}{x(\ln x)^p}$（$x\ge2$），则 $f(x)>0$，且
$$
f'(x)=-\frac{\ln x+p}{x^2(\ln x)^{p+1}},
$$
故 $x$ 充分大时 $f$ 单调递减。改变有限项不影响敛散性，可对充分大的 $x$ 用 [[ANL-THM-041]]。令 $u=\ln x$，则
$$
\int_2^{\infty}\frac{dx}{x(\ln x)^p}=\int_{\ln2}^{\infty}\frac{du}{u^p},
$$
该积分当且仅当 $p>1$ 时收敛，故原级数当且仅当 $p>1$ 时收敛。$\blacksquare$

### 第 4 题

**解：** 取 $a_n=2^{-n+(-1)^n}>0$，则 $\dfrac{a_{n+1}}{a_n}=2^{-1-2(-1)^n}$ 在 $n$ 为偶数时等于 $\frac18$、为奇数时等于 $2$，故比值极限不存在，比值判别法失效。而 $\sqrt[n]{a_n}=2^{-1+(-1)^n/n}\to\frac12<1$，由 [[ANL-THM-040]]，级数收敛。故根值判别法强于比值判别法。$\blacksquare$

</details>

## 考察点

- [[ANL-THM-039]] 比值判别法：阶乘结构的化简约简
- [[ANL-THM-040]] 根值判别法：$n$ 次幂开方与参数边界
- [[ANL-THM-041]] 积分判别法：单调递减条件、换元 $u=\ln x$ 与 $p=1$ 临界
- 失效时改用必要条件；根值判别法强于比值判别法
