---
title: "行列式与矩阵运算综合"
type: problem
id: ALG-PROB-026
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 矩阵运算
  - 可逆矩阵
depends:
  - ALG-THM-010
  - ALG-THM-015
  - ALG-THM-017
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4–§2.5"
difficulty: 3
related:
  - ALG-THM-011
  - ALG-THM-016
tests:
  - ALG-THM-010
  - ALG-THM-015
  - ALG-THM-017
---

## 题目

设 $A,B$ 都是 $n$ 阶方阵，且 $\det A = 2$，$\det B = -3$。

1. 求 $\det(AB)$、$\det(A^{\mathsf T}B^{-1})$、$\det(2A)$ 与 $\det(A^{*})$，其中 $A^{*}$ 为 $A$ 的伴随矩阵。
2. 证明：若 $A^2=A$，则 $\det A \in \{0,1\}$。
3. 设 $A$ 为 $3$ 阶方阵且 $A^2=2A$。证明：$A$ 可逆当且仅当 $A=2I$；并给出一个满足 $A^2=2A$ 但不可逆的非零矩阵例子。

## 提示

<details><summary>点击展开提示</summary>

第 1 问逐条使用行列式的乘法定理、转置不变性、数乘性质与伴随矩阵公式；第 2 问先看 $A(A-I)=0$，再对两边取行列式；第 3 问由 $A(A-2I)=0$ 讨论可逆性，并尝试秩为 $1$ 的投影矩阵作为不可逆例子。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。**

由行列式乘法定理（[[ALG-THM-015]]），
$$
\det(AB)=\det A\cdot\det B=2\cdot(-3)=-6.
$$

由 $\det(A^{\mathsf T})=\det A$、$\det(B^{-1})=(\det B)^{-1}$ 及乘法定理，
$$
\det(A^{\mathsf T}B^{-1})=\det A\cdot(\det B)^{-1}
=2\cdot\left(-\frac13\right)=-\frac23.
$$

由 $n$ 阶矩阵的数乘性质 $\det(kA)=k^n\det A$（[[ALG-THM-010]]），
$$
\det(2A)=2^n\det A=2^{n+1}.
$$

由伴随矩阵公式 $AA^{*}=(\det A)I$（[[ALG-THM-017]]），两边取行列式得
$$
\det A\cdot\det(A^{*})=(\det A)^n.
$$
因 $\det A=2\ne 0$，故
$$
\det(A^{*})=(\det A)^{n-1}=2^{n-1}.
$$

**第 2 问。**

由 $A^2=A$ 得 $A(A-I)=0$。两边取行列式，利用乘法定理：
$$
\det A\cdot\det(A-I)=\det 0=0.
$$
因此 $\det A=0$ 或 $\det(A-I)=0$。

- 若 $\det A=0$，则 $\det A=0\in\{0,1\}$。
- 若 $\det A\ne 0$，则 $A$ 可逆。在 $A(A-I)=0$ 两边左乘 $A^{-1}$，得 $A-I=0$，即 $A=I$，于是 $\det A=1$。

综上，$\det A\in\{0,1\}$。$\blacksquare$

**第 3 问。**

由 $A^2=2A$ 得 $A(A-2I)=0$。

先证“若 $A$ 可逆，则 $A=2I$”。在 $A(A-2I)=0$ 两边左乘 $A^{-1}$，得 $A-2I=0$，即 $A=2I$。

反过来，$A=2I$ 满足
$$
(2I)^2=4I=2(2I),
$$
且 $\det(2I)=2^3=8\ne0$，故 $A=2I$ 确实可逆。因此“$A$ 可逆”等价于“$A=2I$”。

当 $A\ne 2I$ 时，若 $A$ 可逆，则由上段必有 $A=2I$，矛盾，故 $A$ 不可逆。不可逆的例子取
$$
A=\begin{pmatrix}2&0&0\\0&0&0\\0&0&0\end{pmatrix},
$$
则 $A^2=2A$，且 $\det A=0$，$A$ 不可逆。$\blacksquare$

</details>

## 考察点

- 行列式乘法定理、转置不变性、数乘性质的综合运用；
- 伴随矩阵公式 $AA^{*}=(\det A)I$ 与 $\det(A^{*})=(\det A)^{n-1}$ 的推导；
- 由矩阵多项式关系 $A(A-kI)=0$ 反推行列式与可逆性的讨论；
- 识别“可逆性断言”的反例，避免把 $A^2=2A$ 误认为一定不可逆。

## 链接

- 行列式基本性质：[[ALG-THM-010]]
- 行列式乘法定理：[[ALG-THM-015]]
- 伴随矩阵与可逆性：[[ALG-THM-017]]
- 相关例题：[[ALG-EX-006]]、[[ALG-EX-031]]
