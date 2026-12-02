---
title: "维数公式与直和综合"
type: problem
id: ALG-PROB-024
subject: algebra
chapter: 04-linear-spaces
tags:
  - 维数公式
  - 直和
  - 综合
depends:
  - ALG-DEF-029
  - ALG-THM-030
  - ALG-THM-031
  - ALG-THM-034
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.5 习题"
difficulty: 3
tests:
  - ALG-THM-030
  - ALG-THM-031
related:
  - ALG-EX-036
  - ALG-PROB-014
  - ALG-PROB-015
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $V$ 是 $n$ 维线性空间，$U, W$ 是 $V$ 的子空间。

<!-- markdownlint-disable MD029 -->

1. 证明：$U + W$ 是直和，当且仅当

$$
\dim(U + W) = \dim U + \dim W.
$$

2. 设 $\dim U = r$，$\dim W = s$，且 $r + s = n$。证明：

$$
V = U \oplus W \iff U + W = V.
$$

3. 在 $\mathbb{R}^4$ 中取

$$
U = \{(x_1,x_2,x_3,x_4) \mid x_1 + x_2 = 0,\ x_3 + x_4 = 0\},
$$
$$
W = \{(x_1,x_2,x_3,x_4) \mid x_1 - x_2 = 0,\ x_3 - x_4 = 0\}.
$$
求 $\dim U$、$\dim W$、$\dim(U \cap W)$，并判断 $\mathbb{R}^4 = U \oplus W$ 是否成立。

<!-- markdownlint-enable MD029 -->

## 提示

<details><summary>点击展开提示</summary>

- **第 1 问**：由维数公式，$\dim(U+W) = \dim U + \dim W - \dim(U \cap W)$；“是直和”等价于 $U \cap W = \{0\}$。
- **第 2 问**：一个方向由直和的定义直接得到；另一个方向把 $U + W = V$ 代入维数公式。
- **第 3 问**：$U$ 由两个齐次方程确定，故 $\dim U = 4 - 2 = 2$；同理 $\dim W = 2$。交集要把四个方程联立，注意四个方程不一定彼此独立。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 由维数公式（[[ALG-THM-030]]），
$$
\dim(U + W) = \dim U + \dim W - \dim(U \cap W).
$$
若 $U + W$ 是直和，则 $U \cap W = \{0\}$，即 $\dim(U \cap W) = 0$，代入上式得 $\dim(U + W) = \dim U + \dim W$。

反之，若 $\dim(U + W) = \dim U + \dim W$，代入维数公式得 $\dim(U \cap W) = 0$，于是 $U \cap W = \{0\}$，即 $U + W$ 是直和。所以两个条件等价，这正是 [[ALG-THM-031]] 的等价判定之一。

**第 2 问。** 若 $V = U \oplus W$，则按定义 $U + W = V$。

反之，设 $U + W = V$。由 $\dim U + \dim W = n = \dim V$ 及维数公式，
$$
\dim(U \cap W) = \dim U + \dim W - \dim(U + W) = n - n = 0,
$$
故 $U \cap W = \{0\}$，于是 $V = U + W = U \oplus W$。

**第 3 问。** $U$ 由两个齐次方程 $x_1 + x_2 = 0$、$x_3 + x_4 = 0$ 确定，两个方程互不蕴含，系数矩阵的秩为 $2$，故 $\dim U = 4 - 2 = 2$。同理 $\dim W = 2$。

交集 $U \cap W$ 由四个方程联立确定：
$$
x_1 + x_2 = 0, \quad x_1 - x_2 = 0, \quad x_3 + x_4 = 0, \quad x_3 - x_4 = 0.
$$
前两个方程只涉及 $x_1, x_2$，相加得 $2x_1 = 0$，故 $x_1 = x_2 = 0$；后两个方程同理给出 $x_3 = x_4 = 0$。因此 $U \cap W = \{0\}$，$\dim(U \cap W) = 0$。

由维数公式，
$$
\dim(U + W) = 2 + 2 - 0 = 4 = \dim \mathbb{R}^4,
$$
故 $U + W = \mathbb{R}^4$（[[ALG-THM-034]]）。又 $U \cap W = \{0\}$，于是 $\mathbb{R}^4 = U \oplus W$。

这也可以直接验证：对任意 $(a,b,c,d) \in \mathbb{R}^4$，
$$
(a,b,c,d) = \left(\frac{a-b}{2}, \frac{b-a}{2}, \frac{c-d}{2}, \frac{d-c}{2}\right) + \left(\frac{a+b}{2}, \frac{a+b}{2}, \frac{c+d}{2}, \frac{c+d}{2}\right),
$$
第一个向量属于 $U$，第二个向量属于 $W$，说明和确实覆盖整个 $\mathbb{R}^4$。

$\blacksquare$

</details>

## 考察点

- [[ALG-THM-030]] 维数公式
- [[ALG-THM-031]] 直和的等价判定
- [[ALG-THM-034]] 子空间维数不超过全空间维数
- 维数条件与直和条件的相互推出
- 齐次方程组解空间的维数与交的计算

## 链接

- 前置：[[ALG-DEF-029]] 子空间的和与直和
- 核心定理：[[ALG-THM-030]] 维数公式、[[ALG-THM-031]] 直和的等价判定
- 相关例题：[[ALG-EX-036]] 子空间的和、直和与维数公式
- 相关习题：[[ALG-PROB-014]] 维数公式应用、[[ALG-PROB-015]] 直和判定与构造
