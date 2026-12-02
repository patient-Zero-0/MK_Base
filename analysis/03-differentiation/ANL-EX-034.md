---
title: "分段函数在分界点处的可导性与连续性"
type: example
id: ANL-EX-034
subject: analysis
chapter: 03-differentiation
tags:
  - 微分
  - 可导性
  - 连续性
  - 分段函数
depends:
  - ANL-DEF-008
  - ANL-DEF-014
  - ANL-THM-016
  - ANL-THM-017
  - ANL-THM-018
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §4.1、§4.2 例题"
difficulty: 4
illustrates:
  - ANL-THM-016
  - ANL-THM-017
related:
  - ANL-EX-008
  - ANL-EX-009
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设
$$
f(x) = \begin{cases} x^2 \sin \dfrac{1}{x}, & x \ne 0, \\ 0, & x = 0, \end{cases}
\qquad
g(x) = \begin{cases} x^2 \sin \dfrac{1}{x}, & x \ne 0, \\ 1, & x = 0. \end{cases}
$$

1. 求 $f'(0)$，并借此说明 $f$ 在 $0$ 处连续；
2. 用求导四则运算求 $x \ne 0$ 时的 $f'(x)$；
3. 判断 $g$ 在 $0$ 处是否可导，并说明理由。

## 分析

- 分界点处只能用导数定义：差商为 $[f(x) - f(0)]/(x - 0) = x \sin(1/x)$，其极限由 $|x \sin(1/x)| \le |x|$ 控制。
- 一旦证得 $f'(0)$ 存在，由"可导必连续"（[[ANL-THM-016]]）立刻得到 $f$ 在 $0$ 处连续，无需再单独验证连续性。这是该定理的典型用法。
- $x \ne 0$ 处的导数用乘积法则与链式法则，即求导四则运算（[[ANL-THM-017]]）的应用。
- $g$ 在 $0$ 处不连续，由 [[ANL-THM-016]] 的逆否命题直接得不可导。

## 证明 / 解答

**解：**

**第 1 问。** 在 $0$ 处考察差商
$$
\frac{f(x) - f(0)}{x - 0} = \frac{x^2 \sin(1/x)}{x} = x \sin \frac{1}{x}.
$$
由 $\left| x \sin \dfrac{1}{x} \right| \le |x|$，当 $0 < |x| < \varepsilon$ 时该式绝对值小于 $\varepsilon$，故
$$
f'(0) = \lim_{x \to 0} x \sin \frac{1}{x} = 0.
$$
由 [[ANL-THM-016]]，$f$ 在 $0$ 处连续。

**第 2 问。** 当 $x \ne 0$ 时 $f(x) = x^2 \sin(1/x)$。由 [[ANL-THM-017]] 的乘积法则与 [[ANL-THM-018]] 的链式法则，
$$
f'(x) = 2x \sin \frac{1}{x} + x^2 \cdot \cos \frac{1}{x} \cdot \left( -\frac{1}{x^2} \right) = 2x \sin \frac{1}{x} - \cos \frac{1}{x}.
$$

**第 3 问。** 当 $x \to 0$ 时 $x^2 \sin(1/x) \to 0$（由 $|x^2 \sin(1/x)| \le x^2$），而 $g(0) = 1$，故 $g$ 在 $0$ 处不连续。由 [[ANL-THM-016]] 的逆否命题，$g$ 在 $0$ 处不可导。

## 关键技巧

- **分界点用定义**：分段函数在分界点的可导性必须回到差商极限，不能直接套求导法则。
- **有界振荡因子**：$|\sin(1/x)| \le 1$，故 $x \sin(1/x)$ 被 $|x|$ 控制；"无穷小乘有界量"是常用手法。
- **定理的逆否用法**：不连续则不可导，可用来快速否定可导性。

## 变式

- **变式 1**：判断 $f'$ 在 $0$ 处是否连续。提示：$f'(x) = 2x \sin(1/x) - \cos(1/x)$，取 $x_k = 1/(2k\pi)$ 与 $y_k = 1/((2k+1)\pi)$，$f'$ 分别趋于 $-1$ 与 $1$，故 $f'$ 在 $0$ 处不连续。这说明可导推不出导函数连续。
- **变式 2**：把 $f$ 中的 $x^2$ 改为 $x^3$，考察 $f'$ 在 $0$ 处是否连续。提示：此时 $f'(x) = 3x^2 \sin(1/x) - x \cos(1/x) \to 0 = f'(0)$，故连续。

## 链接

- 所用定理：[[ANL-THM-016]] 可导必连续、[[ANL-THM-017]] 求导四则运算
- 前置：[[ANL-DEF-014]] 导数、[[ANL-THM-018]] 复合函数求导
- 相关例题：[[ANL-EX-008]] 用定义求初等函数的导数
