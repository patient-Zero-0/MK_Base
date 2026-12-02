---
title: "对称多项式化初等对称多项式"
type: problem
id: ALG-PROB-004
subject: algebra
chapter: 01-polynomials
tags:
  - 多项式
  - 对称多项式
  - 初等对称多项式
  - 判别式
depends:
  - ALG-DEF-008
  - ALG-DEF-006
uses: []
status: stable
source: "丘维声《高等代数》第3版 §1.5 习题"
difficulty: 4
tests:
  - ALG-DEF-008
  - ALG-DEF-006
related:
  - ALG-THM-005
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $n = 3$，变量为 $x_1, x_2, x_3$，初等对称多项式为

$$
\sigma_1 = x_1 + x_2 + x_3, \quad \sigma_2 = x_1 x_2 + x_1 x_3 + x_2 x_3, \quad \sigma_3 = x_1 x_2 x_3.
$$

把下列对称多项式表示为 $\sigma_1, \sigma_2, \sigma_3$ 的多项式：

1. $F_1 = x_1^2 + x_2^2 + x_3^2$；
2. $F_2 = x_1^2 x_2 + x_1 x_2^2 + x_1^2 x_3 + x_1 x_3^2 + x_2^2 x_3 + x_2 x_3^2$；
3. $F_3 = (x_1 - x_2)^2 (x_2 - x_3)^2 (x_3 - x_1)^2$。

## 提示

<details><summary>点击展开提示</summary>

- **第 1 题**：展开 $\sigma_1^2$，注意交叉项成对出现。
- **第 2 题**：展开 $\sigma_1 \sigma_2$，数一数其中出现哪些项、$x_1 x_2 x_3$ 出现几次。
- **第 3 题**：$F_3$ 是三次方程 $x^3 + ax^2 + bx + c = (x-x_1)(x-x_2)(x-x_3)$ 的判别式，判别式的标准公式为 $\Delta = a^2 b^2 - 4b^3 - 4a^3 c - 27c^2 + 18abc$；再用 Vieta 公式把 $a, b, c$ 换成 $\sigma_1, \sigma_2, \sigma_3$，注意符号。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

### 第 1 题

展开 $\sigma_1^2$：

$$
\sigma_1^2 = (x_1 + x_2 + x_3)^2 = x_1^2 + x_2^2 + x_3^2 + 2(x_1 x_2 + x_1 x_3 + x_2 x_3) = F_1 + 2\sigma_2.
$$

故

$$
\boxed{F_1 = \sigma_1^2 - 2\sigma_2}.
$$

### 第 2 题

展开 $\sigma_1 \sigma_2$：把 $\sigma_1$ 的每一项乘 $\sigma_2$ 的每一项，得 9 项。按字母顺序整理：

$$
\begin{aligned}
\sigma_1 \sigma_2
&= (x_1 + x_2 + x_3)(x_1 x_2 + x_1 x_3 + x_2 x_3) \\
&= (x_1^2 x_2 + x_1^2 x_3 + x_1 x_2 x_3) + (x_1 x_2^2 + x_1 x_2 x_3 + x_2^2 x_3) + (x_1 x_2 x_3 + x_1 x_3^2 + x_2 x_3^2) \\
&= F_2 + 3 x_1 x_2 x_3 = F_2 + 3\sigma_3.
\end{aligned}
$$

故

$$
\boxed{F_2 = \sigma_1 \sigma_2 - 3\sigma_3}.
$$

### 第 3 题

把 $F_3$ 看作三次方程

$$
x^3 + a x^2 + b x + c = (x - x_1)(x - x_2)(x - x_3)
$$

的判别式。按其标准公式

$$
\Delta = a^2 b^2 - 4b^3 - 4a^3 c - 27c^2 + 18abc.
$$

由 Vieta 公式（见 [[ALG-DEF-008]]）：

$$
a = -(x_1 + x_2 + x_3) = -\sigma_1, \qquad b = \sigma_2, \qquad c = -\sigma_3.
$$

逐项代入：

$$
a^2 b^2 = \sigma_1^2 \sigma_2^2, \qquad -4b^3 = -4\sigma_2^3,
$$

$$
-4a^3 c = -4(-\sigma_1)^3 (-\sigma_3) = -4\sigma_1^3 \sigma_3, \qquad -27c^2 = -27\sigma_3^2,
$$

$$
18abc = 18(-\sigma_1)(\sigma_2)(-\sigma_3) = 18\sigma_1\sigma_2\sigma_3.
$$

相加得

$$
\boxed{F_3 = \sigma_1^2 \sigma_2^2 - 4\sigma_2^3 - 4\sigma_1^3 \sigma_3 - 27\sigma_3^2 + 18\sigma_1\sigma_2\sigma_3}.
$$

**独立验算。** 取 $x_1 = 1$，$x_2 = 2$，$x_3 = 3$。此时 $\sigma_1 = 6$，$\sigma_2 = 11$，$\sigma_3 = 6$。左边

$$
F_3 = (1-2)^2 (2-3)^2 (3-1)^2 = 1 \cdot 1 \cdot 4 = 4.
$$

右边代入：

$$
6^2 \cdot 11^2 - 4 \cdot 11^3 - 4 \cdot 6^3 \cdot 6 - 27 \cdot 6^2 + 18 \cdot 6 \cdot 11 \cdot 6
= 4356 - 5324 - 5184 - 972 + 7128 = 4.
$$

两边相等，公式可信。$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-008]] 初等对称多项式的定义与 Vieta 公式
- [[ALG-DEF-008]] 对称多项式基本定理：每个对称多项式都可唯一地表为初等对称多项式的多项式
- [[ALG-DEF-006]] 根与重数：Vieta 公式中"计重数"的根与系数关系
