---
title: "Cauchy 中值定理、L'Hospital 法则与 Taylor 公式综合"
type: problem
id: ANL-PROB-032
subject: analysis
chapter: 03-differentiation
tags:
  - 微分
  - 中值定理
  - L'Hospital
  - Taylor 公式
depends:
  - ANL-DEF-012
  - ANL-DEF-014
  - ANL-DEF-017
  - ANL-THM-022
  - ANL-THM-023
  - ANL-THM-024
  - ANL-THM-025
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §6.1–§6.3 习题（综合改编）"
difficulty: 4
tests:
  - ANL-THM-023
  - ANL-THM-024
  - ANL-THM-025
related:
  - ANL-PROB-013
  - ANL-EX-010
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. **Cauchy 中值定理**：设 $0<a<b$，证明存在 $\xi\in(a,b)$ 使 $\frac{b^2-a^2}{\ln b-\ln a}=2\xi^2$。
2. **L'Hospital 法则**：
    (a) 计算 $\displaystyle\lim_{x\to0}\frac{1-\cos x}{x^2}$；
    (b) 判断正误并说明理由：对 $\displaystyle\lim_{x\to\infty}\frac{x+\sin x}{x+\cos x}$ 用 L'Hospital 法则得 $\displaystyle\lim_{x\to\infty}\frac{1+\cos x}{1-\sin x}$，因该极限不存在，故原极限不存在。
3. **Taylor 公式**：证明对任意 $x>0$，$\displaystyle x-\frac{x^2}{2}<\ln(1+x)<x$。

## 提示

<details><summary>点击展开提示</summary>

- **第 1 题**：取 $f(x)=x^2$、$g(x)=\ln x$，验证 [[ANL-THM-023]] 的条件；$g'(x)=\frac1x\ne0$ 需要 $x>0$，这正是 $0<a<b$ 的作用。
- **第 2 题**：先确认不定式类型与 $g'\ne0$。(a) 中导数比极限存在即可下结论；(b) 中导数比极限不存在只说明法则不适用。
- **第 3 题**：在 $x_0=0$ 处写一阶 Taylor 公式与 Lagrange 余项，再由 $\xi>0$ 放缩。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

### 第 1 题

**解：** 取 $f(x)=x^2$、$g(x)=\ln x$。$0<a<b$ 保证两者连续、可导且 $g'(x)=\frac1x\ne0$，满足 [[ANL-THM-023]]。于是存在 $\xi\in(a,b)$ 使 $\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(\xi)}{g'(\xi)}$，即
$$
\frac{b^2-a^2}{\ln b-\ln a}=\frac{2\xi}{1/\xi}=2\xi^2. \quad\blacksquare
$$

### 第 2 题

**(a) 解：** $x\to0$ 时分子、分母趋于 $0$，且 $g'(x)=2x\ne0$，满足 [[ANL-THM-024]] 的 $\frac00$ 型条件。由
$$
\lim_{x\to0}\frac{1-\cos x}{x^2}=\lim_{x\to0}\frac{\sin x}{2x}=\frac12
$$
（导数比极限存在），原极限为 $\dfrac12$。$\blacksquare$

**(b) 解：** 不正确。原式为 $\frac\infty\infty$ 型，但 [[ANL-THM-024]] 要求导数比极限存在（或为无穷）；$\dfrac{1+\cos x}{1-\sin x}$ 无极限，故法则不能使用。使用失败不能推出原极限不存在，因为
$$
\frac{x+\sin x}{x+\cos x}=\frac{1+\frac{\sin x}{x}}{1+\frac{\cos x}{x}}\to1. \quad\blacksquare
$$

### 第 3 题

**解：** 设 $f(t)=\ln(1+t)$，则 $f'(t)=\dfrac{1}{1+t}$、$f''(t)=-\dfrac{1}{(1+t)^2}$。由 [[ANL-THM-025]] 的 Lagrange 余项，存在 $\xi\in(0,x)$ 使
$$
\ln(1+x)=x-\frac{x^2}{2(1+\xi)^2}.
$$
由 $0<\xi<x$ 得 $0<\dfrac{x^2}{2(1+\xi)^2}<\dfrac{x^2}{2}$，故 $x-\dfrac{x^2}{2}<\ln(1+x)<x$。$\blacksquare$

</details>

## 考察点

- [[ANL-THM-023]] Cauchy 中值定理：函数选取、条件验证与结论整理
- [[ANL-THM-024]] L'Hospital 法则：不定式识别、条件检验与边界判断
- [[ANL-THM-025]] Taylor 公式：Lagrange 余项的书写与不等式放缩
