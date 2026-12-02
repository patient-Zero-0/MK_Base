---
title: "Cayley–Hamilton 应用 / Jordan 标准形"
type: example
id: ALG-EX-017
subject: algebra
chapter: 05-linear-maps
tags:
  - Cayley-Hamilton
  - 矩阵幂
  - 逆矩阵
  - Jordan 标准形
depends:
  - ALG-DEF-036
  - ALG-DEF-039
  - ALG-THM-041
  - ALG-THM-042
  - ALG-THM-043
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.5、§5.6"
difficulty: 4
illustrates:
  - ALG-THM-041
  - ALG-THM-042
  - ALG-THM-043
related:
  - ALG-EX-039
  - ALG-EX-040
applications:
  - "控制理论：离散线性系统的状态转移矩阵 $A^n$ 由 Cayley–Hamilton 定理化为多项式"
---

## 题目

设 $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$。

1. 求特征多项式 $\chi_A(\lambda)$，并验证 Cayley–Hamilton 定理；
2. 用 Cayley–Hamilton 定理求 $A^{-1}$；
3. 求 $A^n$（$n$ 为正整数），并用 Jordan 标准形的观点解释结果。

## 分析

$\chi_A(\lambda) = (\lambda - 2)^2$，Cayley–Hamilton 定理给出 $(A - 2I)^2 = 0$，这是"矩阵满足二次关系"的最简单例子：$A^2 - 4A + 4I = 0$。由此可以在两边乘 $A^{-1}$ 得到逆矩阵的公式，也可以通过令 $N = A - 2I$、把 $A$ 写成"数量矩阵加幂零矩阵"来求幂。

幂零部分 $N$ 满足 $N^2 = 0$，二项式展开因此只剩两项，这就是本题第 3 问能写出封闭形式的根源。从 Jordan 标准形看，$A$ 本身就是一个 $2$ 阶 Jordan 块，$N$ 正是它严格上三角的"链"部分。

## 解答

**解：**

**第 1 问。** 计算
$$
\chi_A(\lambda) = \det(\lambda I - A) = \det \begin{pmatrix} \lambda - 2 & -1 \\ 0 & \lambda - 2 \end{pmatrix} = (\lambda - 2)^2.
$$
直接验证：
$$
\chi_A(A) = (A - 2I)^2 = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}^2 = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}.
$$

**第 2 问。** 由 $\chi_A(A) = A^2 - 4A + 4I = 0$ 且 $\det A = 4 \neq 0$，两边左乘 $A^{-1}$ 得
$$
A - 4I + 4A^{-1} = 0 \quad \Longrightarrow \quad A^{-1} = \frac{1}{4}(4I - A) = \begin{pmatrix} \frac{1}{2} & -\frac{1}{4} \\ 0 & \frac{1}{2} \end{pmatrix}.
$$
验算：$A A^{-1} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$。

**第 3 问。** 令 $N = A - 2I = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$，则 $N^2 = 0$，且
$$
A^n = (2I + N)^n = 2^n I + n 2^{n-1} N = \begin{pmatrix} 2^n & n 2^{n-1} \\ 0 & 2^n \end{pmatrix}.
$$
取 $n = 2$ 验证：$\begin{pmatrix} 4 & 4 \\ 0 & 4 \end{pmatrix} = A^2$。

Jordan 标准形的观点：$A$ 的特征值为 $2$，几何重数 $\dim \ker(A - 2I) = 1$，故 $A$ 相似于唯一的 $2$ 阶 Jordan 块 $J_2(2) = A$；最小多项式 $m_A(\lambda) = (\lambda - 2)^2$ 与特征多项式相同，因为 $A$ 不是数量矩阵。幂零部分 $N$ 就是该 Jordan 块的链部分。$\blacksquare$

## 关键技巧

- **Cayley–Hamilton 降次**：把 $A^n$ 的高次关系化为 $I, A, \ldots, A^{n-1}$ 的线性组合。
- **求逆的乘法技巧**：常数项非零时，把 $\chi_A(A) = 0$ 中的 $A$ 提到括号外，即可解出 $A^{-1}$。
- **数量加幂零分解**：$A = \lambda I + N$ 且 $N$ 幂零时，$A^n$ 的二项式展开只有有限项。

## 变式

- **变式 1**：对一般的 $2$ 阶矩阵 $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$，用 Cayley–Hamilton 定理证明 $A^{-1} = \frac{1}{\det A}(\operatorname{tr} A \cdot I - A)$。
- **变式 2**：用第 3 问的公式计算 $A^{10}$。
- **变式 3**：把 $A$ 换成 $3$ 阶 Jordan 块 $J_3(2)$，写出 $J_3(2)^n$ 的公式。

## 链接

- 演示定理：[[ALG-THM-041]] Cayley–Hamilton 定理、[[ALG-THM-042]] 最小多项式、[[ALG-THM-043]] Jordan 标准形
- 前置概念：[[ALG-DEF-036]] 特征多项式、[[ALG-DEF-039]] 最小多项式与 Jordan 标准形
- 相关例题：[[ALG-EX-039]] 最小多项式与对角化判定、[[ALG-EX-040]] Jordan 标准形与正交对角化
- 相关习题：[[ALG-PROB-019]] 最小多项式与 Cayley–Hamilton 综合

## 跨专业应用

- **控制理论**：离散时间线性系统 $x_{k+1} = A x_k$ 的解为 $x_n = A^n x_0$，状态转移矩阵 $A^n$ 由 Cayley–Hamilton 定理化归为有限个矩阵幂的组合，便于数值计算。
