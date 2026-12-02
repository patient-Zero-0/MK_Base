---
title: "整除与互素综合"
type: problem
id: ALG-PROB-001
subject: algebra
chapter: 01-polynomials
tags:
  - 多项式
  - 整除
  - 互素
  - 综合
depends:
  - ALG-DEF-002
  - ALG-DEF-003
  - ALG-THM-003
uses: []
status: stable
source: "丘维声《高等代数》第3版 §1.3 习题"
difficulty: 3
tests:
  - ALG-DEF-002
  - ALG-DEF-003
  - ALG-THM-003
related:
  - ALG-PROB-021
  - ALG-THM-002
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $f(x), g(x), h(x) \in K[x]$，其中 $K$ 是数域。

1. 若 $\gcd(f, g) = 1$ 且 $\gcd(f, h) = 1$，证明 $\gcd(f, gh) = 1$；
2. 若 $\gcd(f, g) = 1$ 且 $f \mid gh$，证明 $f \mid h$（互素版 Euclid 引理）；
3. 举例说明：若去掉 $\gcd(f, g) = 1$ 这一条件，第 2 题的结论不成立。

## 提示

<details><summary>点击展开提示</summary>

- **第 1 题**：把两个互素条件写成 Bézout 等式：存在 $u_1, v_1$ 使 $u_1 f + v_1 g = 1$，存在 $u_2, v_2$ 使 $u_2 f + v_2 h = 1$。把两个等式相乘，再按 $f$ 与 $gh$ 重新分组。
- **第 2 题**：由 $\gcd(f, g) = 1$ 取 $u f + v g = 1$，两边同时乘以 $h$；再用 $f \mid gh$ 把 $gh$ 换成 $f$ 的倍数，提取公因式 $f$。
- **第 3 题**：在 $K = \mathbb{Q}$ 中取 $f$ 与 $g$ 有公共的非常数因式，但让 $h$ 不含这个因式。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

### 第 1 题

由 $\gcd(f, g) = 1$ 及 Bézout 等式（[[ALG-THM-003]]），存在 $u_1, v_1 \in K[x]$ 使

$$
u_1 f + v_1 g = 1.
$$

同理，由 $\gcd(f, h) = 1$，存在 $u_2, v_2 \in K[x]$ 使

$$
u_2 f + v_2 h = 1.
$$

两式相乘：

$$
1 = (u_1 f + v_1 g)(u_2 f + v_2 h) = u_1 u_2 f^2 + u_1 v_2 f h + v_1 u_2 f g + v_1 v_2 g h.
$$

把含 $f$ 的项合并：

$$
1 = \underbrace{(u_1 u_2 f + u_1 v_2 h + v_1 u_2 g)}_{U(x)}\, f + \underbrace{v_1 v_2}_{V(x)}\, (gh).
$$

即存在 $U, V \in K[x]$ 使 $U f + V (gh) = 1$。由互素的 Bézout 判据（[[ALG-THM-003]]），$\gcd(f, gh) = 1$。$\blacksquare$

### 第 2 题

由 $\gcd(f, g) = 1$，存在 $u, v \in K[x]$ 使

$$
u f + v g = 1.
$$

两边乘以 $h$：

$$
u f h + v g h = h.
$$

因 $f \mid gh$，设 $gh = f k$（$k \in K[x]$），代入上式：

$$
u f h + v (f k) = f\,(u h + v k) = h.
$$

所以 $f \mid h$。$\blacksquare$

> **注**：第 2 题也可由第 1 题推出——由第 1 题 $\gcd(f, gh) = 1$，而 $f \mid gh$，故 $f$ 既是 $gh$ 的因式又与 $gh$ 互素，只能是非零常数；首一化后即 $f = 1$，此时 $f \mid h$ 自动成立。这个"特殊情形"说明一般证明必须像上面那样用 Bézout 等式，不能直接由互素推整除。

### 第 3 题

取 $K = \mathbb{Q}$，

$$
f(x) = g(x) = x - 1, \qquad h(x) = x + 1.
$$

则 $\gcd(f, g) = x - 1 \neq 1$，不满足互素条件。但

$$
g(x) h(x) = (x-1)(x+1) = x^2 - 1 = f(x)\cdot(x+1),
$$

故 $f \mid gh$。而 $f \nmid h$，因为 $\deg f = \deg h = 1$，若 $x - 1 \mid x + 1$ 则二者只能相差非零常数倍，但 $x+1 \neq c(x-1)$ 对任何 $c \in \mathbb{Q}$ 都不成立。

这说明互素条件必不可少：$f$ 的因子 $x-1$ 藏在 $g$ 里，**通过乘积 $gh$ 进入了整除关系**，却不在 $h$ 中；只有 $f$ 与 $g$ 互素时，$f$ 才无法"借道"$g$ 隐藏自己。$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-002]] 整除的定义与基本性质（传递性、线性组合）
- [[ALG-DEF-003]] 互素的定义与 Bézout 等式刻画
- [[ALG-THM-003]] 辗转相除法与 Bézout 等式的存在性
- [[ALG-THM-002]] 互素版 Euclid 引理是唯一分解定理唯一性证明的核心
