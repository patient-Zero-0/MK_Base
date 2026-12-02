---
title: "特征多项式与最小多项式的综合应用"
type: problem
id: ALG-PROB-028
subject: algebra
chapter: 05-linear-maps
tags:
  - 特征多项式
  - Cayley-Hamilton
  - 最小多项式
  - 可对角化
depends:
  - ALG-THM-040
  - ALG-THM-041
  - ALG-THM-042
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4–§5.5"
difficulty: 4
related:
  - ALG-THM-039
  - ALG-THM-043
tests:
  - ALG-THM-040
  - ALG-THM-041
  - ALG-THM-042
---

## 题目

设 $A$ 是 $3$ 阶复方阵，其特征多项式为
$$
\chi_A(\lambda)=\lambda^3-3\lambda^2+2\lambda.
$$

1. 求 $A$ 的全部特征值，并写出 $\operatorname{tr}(A)$ 与 $\det(A)$。
2. 不具体求特征向量，判断 $A$ 是否一定可对角化；若不是，说明还缺少什么条件。
3. 用 Cayley–Hamilton 定理化简 $A^4$。
4. 若已知 $A$ 的最小多项式为 $m_A(\lambda)=\lambda(\lambda-1)(\lambda-2)$，证明 $A$ 可对角化。

## 提示

<details><summary>点击展开提示</summary>

第 1 问分解 $\chi_A$；第 2 问注意特征值互异是可对角化的充分条件，但题目没有说明 $\chi_A$ 是否有重根；第 3 问由 $\chi_A(A)=0$ 将 $A^3$ 用低次项表示；第 4 问用最小多项式无重根与可对角化判据。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。**

$$
\chi_A(\lambda)=\lambda(\lambda-1)(\lambda-2),
$$
故特征值为 $0,1,2$。由特征多项式的根与系数关系（[[ALG-THM-038]]），
$$
\operatorname{tr}(A)=0+1+2=3,\qquad \det(A)=0\cdot1\cdot2=0.
$$

**第 2 问。**

$A$ 的三个特征值 $0,1,2$ 互不相同。由“不同特征值的特征向量线性无关”（[[ALG-THM-039]]），$A$ 有 $3$ 个线性无关的特征向量，因此 $A$ 一定可对角化。

更一般地，若特征多项式只有互异单根，则矩阵必可对角化；本题的特征多项式已经给出三个互异根，故结论确定，不需要额外条件。

**第 3 问。**

由 Cayley–Hamilton 定理（[[ALG-THM-041]]），$\chi_A(A)=0$，即
$$
A^3-3A^2+2A=0,
$$
所以
$$
A^3=3A^2-2A.
$$
于是
$$
\begin{aligned}
A^4&=A\cdot A^3=A(3A^2-2A)=3A^3-2A^2\\
&=3(3A^2-2A)-2A^2=9A^2-6A-2A^2\\
&=7A^2-6A.
\end{aligned}
$$
即 $A^4=7A^2-6A$。

**第 4 问。**

最小多项式 $m_A(\lambda)=\lambda(\lambda-1)(\lambda-2)$ 的根为互异单根。由最小多项式与可对角化的关系（[[ALG-THM-042]]）：$A$ 可对角化当且仅当 $m_A(\lambda)$ 无重根（在代数闭域上等价于 $m_A$ 的每个根的重数为 $1$）。

本题 $m_A$ 是三个互异一次因子的乘积，无重根，故 $A$ 可对角化。并且 $A$ 相似于 $\operatorname{diag}(0,1,2)$。$\blacksquare$

</details>

## 考察点

- 由特征多项式读出特征值、迹与行列式；
- 特征值互异是可对角化的充分条件；
- Cayley–Hamilton 定理降幂计算矩阵高次幂；
- 最小多项式无重根与可对角化的等价关系。

## 链接

- 特征多项式：[[ALG-DEF-036]]
- Cayley–Hamilton 定理：[[ALG-THM-041]]
- 最小多项式：[[ALG-THM-042]]
- 相关例题：[[ALG-EX-016]]、[[ALG-EX-039]]
