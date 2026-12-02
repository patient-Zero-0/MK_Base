---
title: "秩不等式证明"
type: problem
id: ALG-PROB-012
subject: algebra
chapter: 03-linear-equations
tags:
  - 秩
  - 不等式
  - 证明
depends:
  - ALG-THM-022
  - ALG-THM-023
  - ALG-THM-025
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3 习题"
difficulty: 5
tests:
  - ALG-THM-023
  - ALG-THM-025
related:
  - ALG-EX-033
  - ALG-PROB-023
---

## 题目

设 $A$ 是 $m \times n$ 矩阵，$B$ 是 $n \times p$ 矩阵，$C$ 是 $p \times q$ 矩阵。

<!-- markdownlint-disable MD029 -->

1. 证明 Sylvester 秩不等式：

$$
\operatorname{rank}(A) + \operatorname{rank}(B) - n \leq \operatorname{rank}(A B).
$$

2. 证明 Frobenius 秩不等式：

$$
\operatorname{rank}(A B) + \operatorname{rank}(B C) \leq \operatorname{rank}(B) + \operatorname{rank}(A B C).
$$

<!-- markdownlint-enable MD029 -->

## 提示

<details><summary>点击展开提示</summary>

- 把矩阵看成线性映射：$T_B: \mathbb{R}^p \to \mathbb{R}^n$，$T_A: \mathbb{R}^n \to \mathbb{R}^m$。核心工具是秩-零化度定理：$\dim \ker T = $ 定义域维数 $-$ 像空间维数（[[ALG-THM-025]]）。
- 第 1 问：考察 $T_A$ 限制在子空间 $\operatorname{im} T_B$ 上，其核是 $\operatorname{im} T_B \cap \ker T_A$。
- 第 2 问：把 $\operatorname{im}(B C)$ 与 $\operatorname{im} B$ 比较，注意 $\operatorname{im}(B C) \subseteq \operatorname{im} B$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

记 $T_M$ 为矩阵 $M$ 对应的线性映射。由 [[ALG-THM-025]]，对任何 $s \times t$ 矩阵 $M$，
$$
\dim \ker T_M = t - \operatorname{rank}(M),
$$
其中 $t$ 是定义域维数。还需一个基本事实：若 $V$ 是线性映射 $T$ 定义域的子空间，则
$$
\dim T(V) = \dim V - \dim(V \cap \ker T).
$$
（把 $T$ 限制在 $V$ 上，其核为 $V \cap \ker T$，像为 $T(V)$，再用上式即可。）

**(1)** 取 $V = \operatorname{im} T_B \subseteq \mathbb{R}^n$，则 $\dim V = \operatorname{rank}(B)$，且
$$
T_A(V) = T_A(\operatorname{im} T_B) = \operatorname{im}(T_A T_B) = \operatorname{im} T_{A B},
$$
故 $\dim T_A(V) = \operatorname{rank}(A B)$。由基本事实，
$$
\operatorname{rank}(A B) = \operatorname{rank}(B) - \dim(V \cap \ker T_A).
$$
又 $V \cap \ker T_A \subseteq \ker T_A$，故
$$
\dim(V \cap \ker T_A) \leq \dim \ker T_A = n - \operatorname{rank}(A).
$$
代入得
$$
\operatorname{rank}(A B) \geq \operatorname{rank}(B) - (n - \operatorname{rank}(A))
= \operatorname{rank}(A) + \operatorname{rank}(B) - n.
$$
Sylvester 不等式得证。

**(2)** 令 $W = \operatorname{im}(T_B T_C) = \operatorname{im} T_{B C}$，$V = \operatorname{im} T_B$。显然 $W \subseteq V \subseteq \mathbb{R}^n$，且
$$
\dim W = \operatorname{rank}(B C),\qquad \dim V = \operatorname{rank}(B).
$$
又 $T_A(W) = \operatorname{im} T_{A B C}$，故 $\dim T_A(W) = \operatorname{rank}(A B C)$；由基本事实，
$$
\operatorname{rank}(A B C) = \dim W - \dim(W \cap \ker T_A) = \operatorname{rank}(B C) - \dim(W \cap \ker T_A).
$$
由 $W \subseteq V$ 得 $W \cap \ker T_A \subseteq V \cap \ker T_A$，故
$$
\dim(W \cap \ker T_A) \leq \dim(V \cap \ker T_A).
$$
再由第一问中对 $V$ 的计算，$\dim(V \cap \ker T_A) = \operatorname{rank}(B) - \operatorname{rank}(A B)$。代入得
$$
\operatorname{rank}(A B C) \geq \operatorname{rank}(B C) - \big(\operatorname{rank}(B) - \operatorname{rank}(A B)\big),
$$
移项即
$$
\operatorname{rank}(A B) + \operatorname{rank}(B C) \leq \operatorname{rank}(B) + \operatorname{rank}(A B C).
$$
Frobenius 不等式得证。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-025]]：秩-零化度定理是两条不等式证明的统一工具，把矩阵的秩翻译成线性映射像空间与核空间的维数。
- [[ALG-THM-023]]：Sylvester 与 Frobenius 不等式是秩的乘法不等式 $\operatorname{rank}(A B) \leq \min\{\operatorname{rank}(A), \operatorname{rank}(B)\}$ 的精细化。
- 子空间包含与维数比较：证明不等式的关键是把“核空间里的交集”用维数上界控制。
- [[ALG-THM-022]]：$\operatorname{rank}(B) = \dim \operatorname{im} T_B$ 的列空间解释。
- 另证思路：Sylvester 不等式也可通过分块矩阵 $\begin{pmatrix} I_n & B \\ A & 0 \end{pmatrix}$ 的初等变换与秩的不变性得到，可作为检验。
