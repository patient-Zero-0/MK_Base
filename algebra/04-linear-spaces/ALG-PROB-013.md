---
title: "子空间与张成证明"
type: problem
id: ALG-PROB-013
subject: algebra
chapter: 04-linear-spaces
tags:
  - 子空间
  - 张成
  - 反例
depends:
  - ALG-DEF-024
  - ALG-DEF-025
  - ALG-THM-034
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.2 习题"
difficulty: 3
tests:
  - ALG-DEF-024
  - ALG-DEF-025
  - ALG-THM-034
related:
  - ALG-EX-012
  - ALG-EX-036
  - ALG-PROB-024
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $S, T$ 是线性空间 $V$ 的子集。证明：

1. $\operatorname{span}(S)$ 是包含 $S$ 的最小子空间；
2. 若 $S \subseteq T$，则 $\operatorname{span}(S) \subseteq \operatorname{span}(T)$，且 $V$ 有限维时 $\dim \operatorname{span}(S) \leq \dim \operatorname{span}(T)$；
3. $\operatorname{span}(S \cap T) \subseteq \operatorname{span}(S) \cap \operatorname{span}(T)$，并举例说明等号不一定成立。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：验证它是子空间，再看最小性。
- 第 2 问：把元素写成 $S$ 中向量的线性组合。
- 第 3 问：取 $S \cap T$ 很小的例子。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** $\operatorname{span}(S)$ 含零向量，对加法与数乘封闭，故是子空间，且 $S \subseteq \operatorname{span}(S)$。若 $W \supseteq S$ 是子空间，则 $\operatorname{span}(S)$ 中元素 $x = \sum a_i v_i$ 的每个 $v_i \in W$，由封闭性得 $x \in W$，故 $\operatorname{span}(S) \subseteq W$，即最小。

**第 2 问。** 任取 $x = \sum a_i v_i \in \operatorname{span}(S)$，$v_i \in S \subseteq T$，故 $x \in \operatorname{span}(T)$，即 $\operatorname{span}(S) \subseteq \operatorname{span}(T)$。$V$ 有限维时，对子空间 $\operatorname{span}(S) \subseteq \operatorname{span}(T)$ 用 [[ALG-THM-034]] 得 $\dim \operatorname{span}(S) \leq \dim \operatorname{span}(T)$。

**第 3 问。** 任取 $x = \sum a_i v_i \in \operatorname{span}(S \cap T)$，则每个 $v_i$ 同时属于 $S$ 与 $T$，故 $x \in \operatorname{span}(S) \cap \operatorname{span}(T)$。

反例：取 $V = \mathbb{R}^2$，$S = \{(1,0),(1,1)\}$，$T = \{(0,1),(1,1)\}$。则 $S \cap T = \{(1,1)\}$，$\operatorname{span}(S \cap T) = \{(t,t)\}$，而 $S$、$T$ 各自线性无关，故 $\operatorname{span}(S) = \operatorname{span}(T) = \mathbb{R}^2$。于是 $(1,0)$ 属于右边但不属于左边，等号不成立。

$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-024]] 子空间判别与最小子空间
- [[ALG-DEF-025]] 张成
- [[ALG-THM-034]] 子空间维数不超过全空间维数
- 反例构造

## 链接

- 前置：[[ALG-DEF-024]]、[[ALG-DEF-025]]
- 相关例题：[[ALG-EX-012]]、[[ALG-EX-036]]
- 相关习题：[[ALG-PROB-024]]
