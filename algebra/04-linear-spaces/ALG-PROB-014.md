---
title: "维数公式应用"
type: problem
id: ALG-PROB-014
subject: algebra
chapter: 04-linear-spaces
tags:
  - 维数
  - 子空间
  - 交
depends:
  - ALG-DEF-029
  - ALG-THM-030
  - ALG-THM-034
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.5 习题"
difficulty: 4
tests:
  - ALG-THM-030
  - ALG-THM-034
related:
  - ALG-EX-036
  - ALG-PROB-015
  - ALG-PROB-024
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $U, W$ 是 $n$ 维线性空间 $V$ 的子空间，$\dim U = r$，$\dim W = s$。

1. 若 $r + s > n$，证明 $\dim(U \cap W) \geq r + s - n$；
2. 若 $r + s = n + 1$，证明 $U \cap W \neq \{0\}$；
3. 举例说明 $r + s = n$ 时 $U \cap W = \{0\}$ 可能成立。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：对 $U + W$ 用维数公式，并用 $U + W \subseteq V$ 给出维数上界。
- 第 2 问：把 $r + s = n + 1$ 代入第 1 问，注意“维数至少为 1”与“含非零向量”等价。
- 第 3 问：在 $\mathbb{R}^n$ 中取两组分量互不重叠的坐标子空间。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 由维数公式（[[ALG-THM-030]]），
$$
\dim(U + W) = \dim U + \dim W - \dim(U \cap W) = r + s - \dim(U \cap W).
$$
又 $U + W$ 是 $V$ 的子空间，由 [[ALG-THM-034]] 得 $\dim(U + W) \leq n$。两式联立得
$$
r + s - \dim(U \cap W) \leq n,
$$
即 $\dim(U \cap W) \geq r + s - n$。

**第 2 问。** 当 $r + s = n + 1$ 时，第 1 问给出 $\dim(U \cap W) \geq 1$，故交集含有非零向量，即 $U \cap W \neq \{0\}$。

**第 3 问。** 取 $V = \mathbb{R}^n$，令
$$
U = \operatorname{span}\{e_1, \ldots, e_r\}, \qquad W = \operatorname{span}\{e_{r+1}, \ldots, e_n\},
$$
其中 $e_i$ 是标准基向量。则 $\dim U = r$，$\dim W = n - r$，故 $r + s = n$。$U$ 中向量的后 $n - r$ 个分量全为零，$W$ 中向量的前 $r$ 个分量全为零，因此 $U \cap W = \{0\}$。此时 $\dim(U \cap W) = 0 = r + s - n$，第 1 问的等号取到。

$\blacksquare$

</details>

## 考察点

- [[ALG-THM-030]] 维数公式的应用
- [[ALG-THM-034]] 子空间维数不超过全空间维数
- 子空间交的维数下界估计与等号分析
- 坐标子空间的构造与交的计算

## 链接

- 前置：[[ALG-DEF-029]] 子空间的和与直和、[[ALG-THM-030]] 维数公式
- 相关例题：[[ALG-EX-036]] 子空间的和、直和与维数公式
- 相关习题：[[ALG-PROB-015]] 直和判定与构造、[[ALG-PROB-024]] 维数公式与直和综合
