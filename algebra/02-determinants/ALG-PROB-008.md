---
title: "行列式不等式与估阶"
type: problem
id: ALG-PROB-008
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Hadamard不等式
  - 不等式估计
depends:
  - ALG-DEF-010
  - ALG-THM-010
  - ALG-THM-015
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2 习题"
difficulty: 4
tests:
  - ALG-DEF-010
  - ALG-THM-010
  - ALG-THM-015
---

## 题目

设 $A = (a_{ij})$ 是 $n$ 阶实矩阵，行向量为 $\alpha_1, \ldots, \alpha_n$。

1. 证明 Hadamard 不等式：$\lvert \det A \rvert \leq \prod\limits_{i=1}^{n} \lVert \alpha_i \rVert$。
2. 若 $\lvert a_{ij} \rvert \leq M$，证明 $\lvert \det A \rvert \leq n^{n/2} M^n$。
3. $n = 2$、$M = 1$ 时第 2 问的等号能否取到？举例说明。

## 提示

<details><summary>点击展开提示</summary>

- 若行向量线性相关，则 $\det A = 0$，结论显然；否则作 Gram–Schmidt 正交化，把 $A$ 写成 $CQ$（$C$ 上三角，$Q$ 的行向量标准正交）。
- 用 [[ALG-THM-015]] 与 Cauchy–Schwarz 估计 $C$ 的对角元；第 2 问对行范数放缩；第 3 问取行向量正交的例子。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**第 1 问。** 若 $\alpha_1, \ldots, \alpha_n$ 线性相关，则 $\det A = 0$，结论成立。否则对行向量作 Gram–Schmidt 正交化，得标准正交组 $q_1, \ldots, q_n$ 与上三角矩阵 $C = (c_{ki})$，使
$$
\alpha_k = c_{k1}q_1 + \cdots + c_{kk}q_k,\qquad c_{kk} = \langle \alpha_k, q_k \rangle > 0.
$$
则 $A = CQ$，其中 $Q$ 的行向量标准正交，故 $\lvert \det Q \rvert = 1$。由 [[ALG-THM-015]] 与 Cauchy–Schwarz 不等式，
$$
\lvert \det A \rvert = \lvert \det C \rvert = \prod_{k=1}^{n} c_{kk} \leq \prod_{k=1}^{n} \lVert \alpha_k \rVert.
$$

**第 2 问。** 每行满足 $\lVert \alpha_i \rVert \leq \sqrt{nM^2} = \sqrt{n}\,M$，代入第 1 问即得 $\lvert \det A \rvert \leq n^{n/2}M^n$。

**第 3 问。** 能。取 $A = \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$，则 $\det A = 2$，而 $n^{n/2}M^n = 2$，等号成立；此时两行正交，即取等条件。$\blacksquare$

</details>

## 考察点

- [[ALG-DEF-010]]：行列式的定义
- 用 Gram–Schmidt 正交化与 [[ALG-THM-015]] 化为上三角对角元之积
- Cauchy–Schwarz 不等式与等号条件（行向量两两正交）

## 链接

- 前置：[[ALG-DEF-010]]、[[ALG-THM-010]]
- 工具：[[ALG-THM-015]] 行列式乘法定理
