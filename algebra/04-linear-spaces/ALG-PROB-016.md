---
title: "同构的构造与证明"
type: problem
id: ALG-PROB-016
subject: algebra
chapter: 04-linear-spaces
tags:
  - 同构
  - 商空间
  - 构造
depends:
  - ALG-DEF-029
  - ALG-DEF-030
  - ALG-DEF-031
  - ALG-THM-033
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.6 习题"
difficulty: 4
tests:
  - ALG-DEF-030
  - ALG-DEF-031
  - ALG-THM-033
related:
  - ALG-EX-037
  - ALG-PROB-013
  - ALG-PROB-024
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

1. 证明 $\mathbb{R}^2$ 与 $\mathbb{C}$（视为 $\mathbb{R}$ 上的线性空间）同构；
2. 证明 $2 \times 2$ 实矩阵全体 $M_2(\mathbb{R})$ 与 $\mathbb{R}^4$ 同构；
3. 设 $V$ 是 $n$ 维线性空间，$W$ 是 $m$ 维子空间，$V'$ 是 $V$ 的子空间且 $V = W \oplus V'$。证明 $V/W \cong V'$。

## 提示

<details><summary>点击展开提示</summary>

- 第 1、2 问：构造线性双射；第 2 问也可用维数判据（[[ALG-THM-033]]）。
- 第 3 问：用直和分解 $v = w + v'$ 定义 $\varphi(v + W) = v'$，先证良定义（用 $W \cap V' = \{0\}$），再证线性与双射。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 令 $\varphi(a,b) = a + b\mathrm{i}$。它保持加法与数乘；核为零（$\varphi(a,b) = 0$ 推出 $a = b = 0$），且每个复数都有原像，故为线性双射，$\mathbb{R}^2 \cong \mathbb{C}$。

**第 2 问。** 令 $\psi$ 把矩阵按行拉成四元组，矩阵的加法与数乘按分量进行，故 $\psi$ 是线性双射，$M_2(\mathbb{R}) \cong \mathbb{R}^4$。矩阵单位 $E_{11}, E_{12}, E_{21}, E_{22}$ 构成 $M_2(\mathbb{R})$ 的基，故两边维数同为 $4$，由 [[ALG-THM-033]] 亦得同构。

**第 3 问。** 由 $V = W \oplus V'$，每个 $v \in V$ 有唯一分解 $v = w + v'$，其中 $w \in W$、$v' \in V'$。定义
$$
\varphi: V/W \to V', \qquad \varphi(v + W) = v'.
$$

**良定义。** 若 $v_1 + W = v_2 + W$，写 $v_i = w_i + v_i'$，则 $v_1' - v_2' = (v_1 - v_2) - (w_1 - w_2) \in W \cap V' = \{0\}$，故 $v_1' = v_2'$，映射与代表元的选取无关。

**线性性。** 由分解的唯一性，$(v_1 + v_2) + W = (v_1' + v_2') + W$ 且 $v_1' + v_2' \in V'$，故 $\varphi((v_1 + W) + (v_2 + W)) = v_1' + v_2' = \varphi(v_1 + W) + \varphi(v_2 + W)$；数乘同理。

**双射。** 若 $\varphi(v + W) = 0$，则 $v' = 0$，$v = w \in W$，即 $v + W = W$ 是零元，故 $\varphi$ 是单射；对任意 $v' \in V'$ 有 $\varphi(v' + W) = v'$，故为满射。综上 $V/W \cong V'$。

$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-030]] 同构映射与线性双射
- [[ALG-THM-033]] 同构当且仅当维数相等
- [[ALG-DEF-031]] 商空间的代表元与良定义

## 链接

- 前置：[[ALG-DEF-030]] 线性空间的同构、[[ALG-DEF-031]] 商空间、[[ALG-DEF-029]] 子空间的和与直和
- 判据：[[ALG-THM-033]] 同构与维数相等；补空间见 [[ALG-THM-035]]
- 相关例题：[[ALG-EX-037]]
- 相关习题：[[ALG-PROB-013]] 子空间与张成证明
