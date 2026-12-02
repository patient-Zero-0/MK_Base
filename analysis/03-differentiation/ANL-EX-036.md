---
title: "用三种微分工具计算同一个函数极限"
type: example
id: ANL-EX-036
subject: analysis
chapter: 03-differentiation
tags:
  - 微分
  - 中值定理
  - L'Hospital 法则
  - Taylor 公式
depends:
  - ANL-DEF-014
  - ANL-DEF-017
  - ANL-THM-023
  - ANL-THM-024
  - ANL-THM-025
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §6.1、§6.2、§6.3 例题"
difficulty: 4
illustrates:
  - ANL-THM-023
  - ANL-THM-024
  - ANL-THM-025
related:
  - ANL-THM-022
  - ANL-PROB-013
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

计算
$$
L = \lim_{x \to 0} \frac{e^x - 1 - x}{x^2},
$$
并分别用 Cauchy 中值定理（[[ANL-THM-023]]）、L'Hospital 法则（[[ANL-THM-024]]）与 Taylor 公式（[[ANL-THM-025]]）给出论证，比较三法的适用场合。

## 分析

这是 $0/0$ 型极限，三种工具都能算，但成本不同：

1. **Cauchy 中值定理**把差商转化为 $f'(\xi)/g'(\xi)$，转化后的比值极限若易求，就得到原极限；本题分子分母在 $0$ 处都取零，正符合条件。
2. **L'Hospital 法则**是 Cauchy 中值定理的推论，把极限换成导数之比的极限。
3. **Taylor 公式**直接展开分子中被减的函数，用 Lagrange 余项控制误差，一步得到主项。

关键观察：$e^x - 1 - x$ 在 $0$ 处前两阶导数都为零，故展开到二阶才能读出主项。

## 证明 / 解答

**解：**

**方法一：Cauchy 中值定理。** 设 $f(t) = e^t - 1 - t$，$g(t) = t^2$。对 $x > 0$ 在 $[0, x]$ 上用 [[ANL-THM-023]]：$f, g$ 连续、在 $(0, x)$ 内可导，$f(0) = g(0) = 0$，$g'(t) = 2t \ne 0$，故存在 $\xi \in (0, x)$ 使
$$
\frac{f(x) - f(0)}{g(x) - g(0)} = \frac{f'(\xi)}{g'(\xi)} = \frac{e^\xi - 1}{2\xi}.
$$
而 $\dfrac{e^\xi - 1}{\xi}$ 是 $e^t$ 在 $0$ 处的差商，由导数定义其极限为 $1$（参见 [[ANL-EX-008]]）。$x \to 0^+$ 时 $0 < \xi < x$，故 $\xi \to 0^+$，得 $L = 1/2$；$x < 0$ 时对 $[x, 0]$ 同理。

**方法二：L'Hospital 法则。** 分子分母都趋于零，分母导数 $2x$ 在去心邻域内非零，由 [[ANL-THM-024]]，
$$
L = \lim_{x \to 0} \frac{(e^x - 1 - x)'}{(x^2)'} = \lim_{x \to 0} \frac{e^x - 1}{2x} = \frac{1}{2}.
$$

**方法三：Taylor 公式。** 对 $e^t$ 在 $0$ 处用带 Lagrange 余项的 Taylor 公式（[[ANL-THM-025]]），取 $n = 2$：存在介于 $0, x$ 之间的 $\xi$，使
$$
e^x = 1 + x + \frac{x^2}{2} + \frac{e^{\xi}}{6} x^3.
$$
故
$$
\frac{e^x - 1 - x}{x^2} = \frac{1}{2} + \frac{e^\xi}{6} x.
$$
当 $x \to 0$ 时 $\xi \to 0$，$e^\xi \to 1$，故 $e^\xi x/6 \to 0$，所以 $L = 1/2$。

**比较。** 三种方法结论一致；Taylor 公式直接给出主项与余项，对高阶零点最省力。

## 关键技巧

- **Cauchy 中值定理的关键**：比值换成 $f'(\xi)/g'(\xi)$ 后，$\xi$ 虽未知但夹在 $0$ 与 $x$ 之间，故 $x \to 0$ 时 $\xi \to 0$。
- **核对 L'Hospital 的条件**：分子分母同为 $0$、分母导数非零、导数比极限存在。
- **Taylor 余项可控制**：$e^\xi x^3/6$ 与 $x^3$ 同阶，故 $x \to 0$ 时余项趋于零。

## 变式

- **变式 1**：计算 $\lim_{x \to 0} \frac{e^x - 1 - x - x^2/2}{x^3}$。提示：三种方法均可，答案 $1/6$。
- **变式 2**：计算 $\lim_{x \to 0} \frac{\ln(1 + x) - x}{x^2}$。提示：Taylor 展开到二阶，答案 $-1/2$。

## 链接

- 所用定理：[[ANL-THM-023]] Cauchy 中值定理、[[ANL-THM-024]] L'Hospital 法则、[[ANL-THM-025]] Taylor 公式
- 前置：[[ANL-DEF-014]] 导数、[[ANL-DEF-017]] 高阶导数
- 相关：[[ANL-PROB-013]]
