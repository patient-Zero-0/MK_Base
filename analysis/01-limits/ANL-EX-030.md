---
title: "由平方的极限反推数列的极限"
type: example
id: ANL-EX-030
subject: analysis
chapter: 01-limits
tags:
  - 极限
  - 有界性
  - 保号性
depends:
  - ANL-DEF-004
  - ANL-DEF-005
  - ANL-THM-001
  - ANL-THM-002
  - ANL-THM-003
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §2.1、§2.2 例题"
difficulty: 3
illustrates:
  - ANL-THM-001
  - ANL-THM-002
  - ANL-THM-003
related:
  - ANL-EX-003
  - ANL-THM-004
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设数列 $\{a_n\}$ 满足：$a_n \ge 0$ 对一切 $n$ 成立，$\{a_n\}$ 收敛，且
$$
\lim_{n \to \infty} a_n^2 = 4.
$$
求 $\lim_{n \to \infty} a_n$。

## 分析

题中未给 $a_n$ 的表达式，只给平方的极限，思路分三步：

1. 设 $\lim a_n = L$，先证 $a_n^2 \to L^2$。障碍在于因子 $|a_n + L|$ 没有先验上界，此时由"收敛必有界"（[[ANL-THM-002]]）给出统一上界，问题化为控制单个因子 $|a_n - L|$。
2. 同一个数列 $\{a_n^2\}$ 的极限既算出为 $L^2$，又已知为 $4$，二者必须相等——这是唯一性（[[ANL-THM-001]]）的作用。
3. 方程 $L^2 = 4$ 有两个解，需用 $a_n \ge 0$ 筛选；由非严格不等式只能得到 $L \ge 0$，这正是保号性（[[ANL-THM-003]]）的弱形式。

## 证明 / 解答

**解：** 设 $L = \lim_{n \to \infty} a_n$。

**第一步：证明 $a_n^2 \to L^2$。** 由 [[ANL-THM-002]]，存在 $M > 0$ 使 $|a_n| \le M$ 对一切 $n$ 成立，于是
$$
|a_n^2 - L^2| = |a_n - L| \cdot |a_n + L| \le |a_n - L| \cdot (M + |L|).
$$
任给 $\varepsilon > 0$，取 $N$ 使 $n > N$ 时 $|a_n - L| < \varepsilon / (M + |L| + 1)$，则 $|a_n^2 - L^2| < \varepsilon$。故 $a_n^2 \to L^2$。

**第二步：用唯一性解方程。** 已知 $a_n^2 \to 4$，又 $a_n^2 \to L^2$，由 [[ANL-THM-001]] 得 $L^2 = 4$，即 $L = 2$ 或 $L = -2$。

**第三步：用保号性筛选。** 由 $a_n \ge 0$ 对一切 $n$ 成立，按 [[ANL-THM-003]] 的弱形式得 $L \ge 0$，故 $L = 2$。

**讨论。** 若去掉 $a_n \ge 0$ 而保留收敛，$a_n \equiv -2$ 给出极限 $-2$，不能唯一确定；若去掉收敛，$a_n = (-1)^n \left( 2 + \dfrac{1}{n} \right)$ 满足 $a_n^2 \to 4$ 却不收敛。$\blacksquare$

## 关键技巧

- **凑出差**：$|a_n^2 - L^2| = |a_n - L| \cdot |a_n + L|$，一个因子由极限控制，另一个由有界性统一控制。
- **有界性的定位**：[[ANL-THM-002]] 提供与 $n$ 无关的上界 $M$；分母加 $1$ 是为避免 $M + |L| = 0$ 的退化情形。
- **严格不等号不传递**：由 $a_n > 0$ 也只能推出 $L \ge 0$，不能写成 $L > 0$。

## 变式

- **变式 1**：设 $a_n \ge 1$ 且收敛，$a_n^2 + a_n \to 6$，求 $\lim a_n$。提示：仿第一步证 $a_n^2 + a_n \to L^2 + L$，解 $L^2 + L - 6 = 0$，再由 $L \ge 1$ 筛选。
- **变式 2**：设 $a_n \ge 0$ 且收敛，$a_n^3 \to 8$，求 $\lim a_n$。提示：同法证 $a_n^3 \to L^3$，得 $L^3 = 8$，再由 $L \ge 0$ 得 $L = 2$。

## 链接

- 所用定理：[[ANL-THM-001]] 唯一性、[[ANL-THM-002]] 收敛必有界、[[ANL-THM-003]] 保号性
- 前置定义：[[ANL-DEF-004]] 数列收敛、[[ANL-DEF-005]] 有界数列
- 对比例题：[[ANL-EX-003]] 用单调有界定理求递推数列的极限
