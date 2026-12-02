---
title: "用行列式判定矩阵可逆并求逆"
type: example
id: ALG-EX-031
subject: algebra
chapter: 02-determinants
tags:
  - 逆矩阵
  - 行列式判据
  - 伴随矩阵
  - 含参矩阵
depends:
  - ALG-DEF-015
  - ALG-THM-010
  - ALG-THM-012
  - ALG-THM-017
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4"
difficulty: 3
illustrates:
  - ALG-THM-017
  - ALG-THM-012
  - ALG-THM-010
related:
  - ALG-EX-007
  - ALG-PROB-006
corollaries: []
applications: []
---

## 题目

设 $t \in \mathbb{R}$，
$$
A_t = \begin{pmatrix}
t & 1 & 1 \\
1 & t & 1 \\
1 & 1 & t
\end{pmatrix}.
$$

1. 求 $\det A_t$，并确定 $A_t$ 可逆的 $t$ 值；
2. 当 $t = 0$ 时，求 $A_0^{-1}$，并用 $A_0A_0^{-1} = I_3$ 验证；
3. 验证 $\det(A_0^{-1}) = 1/\det A_0$ 与 $\det(A_0^*) = (\det A_0)^2$。

## 分析

判定可逆只需算出行列式：由 [[ALG-THM-017]]，$\det A_t \neq 0$ 时 $A_t$ 可逆，且 $A_t^{-1} = A_t^*/\det A_t$。所以解题分三步：算行列式、判定可逆性、在可逆的参数处求逆。

行列式有明显的对称结构：每行元素之和都等于 $t + 2$。与所有行和相等的行列式一样，把第 2、3 列加到第 1 列即可提出公因子 $t+2$（[[ALG-THM-012]] 保证倍加列变换不改变行列式），再消元化上三角。

$t = 0$ 时 $A_0$ 的对角元全为 $0$、非对角元全为 $1$，九个代数余子式只取 $\pm 1$，伴随矩阵可以整体写出。求出逆矩阵后不要急着结束：用 $A_0A_0^{-1} = I_3$ 与 $\det(A_0^{-1}) = 1/\det A_0$ 两个角度验证，可以同时检查代数余子式的符号与转置排布是否正确。

## 解答

**解：**

**第 1 问。** 第 1 行元素之和为 $t+2$，把第 2、3 列加到第 1 列（倍加列变换，行列式不变，[[ALG-THM-012]]）：
$$
\det A_t = \det\begin{pmatrix}
t+2 & 1 & 1 \\
t+2 & t & 1 \\
t+2 & 1 & t
\end{pmatrix}
= (t+2)\det\begin{pmatrix}
1 & 1 & 1 \\
1 & t & 1 \\
1 & 1 & t
\end{pmatrix}.
$$
把第 1 行的 $-1$ 倍加到第 2、3 行：
$$
\det A_t = (t+2)\det\begin{pmatrix}
1 & 1 & 1 \\
0 & t-1 & 0 \\
0 & 0 & t-1
\end{pmatrix}
= (t+2)(t-1)^2.
$$
由 [[ALG-THM-017]]，$A_t$ 可逆当且仅当 $\det A_t \neq 0$，即 $t \neq 1$ 且 $t \neq -2$。

**第 2 问。** 当 $t = 0$ 时，
$$
A_0 = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix},\qquad \det A_0 = 2.
$$
逐个计算代数余子式，得代数余子式矩阵
$$
(A_{ij}) = \begin{pmatrix} -1 & 1 & 1 \\ 1 & -1 & 1 \\ 1 & 1 & -1 \end{pmatrix}.
$$
该矩阵对称，故伴随矩阵 $A_0^* = (A_{ij})$。由 [[ALG-THM-017]] 的求逆公式，
$$
A_0^{-1} = \frac{1}{\det A_0}A_0^* = \frac{1}{2}\begin{pmatrix} -1 & 1 & 1 \\ 1 & -1 & 1 \\ 1 & 1 & -1 \end{pmatrix}
= \begin{pmatrix}
-\frac{1}{2} & \frac{1}{2} & \frac{1}{2} \\
\frac{1}{2} & -\frac{1}{2} & \frac{1}{2} \\
\frac{1}{2} & \frac{1}{2} & -\frac{1}{2}
\end{pmatrix}.
$$
逐行计算 $A_0A_0^{-1}$。第一行与三列的点积为
$$
0 \cdot \left(-\frac{1}{2}\right) + 1 \cdot \frac{1}{2} + 1 \cdot \frac{1}{2} = 1,\quad
0 \cdot \frac{1}{2} + 1 \cdot \left(-\frac{1}{2}\right) + 1 \cdot \frac{1}{2} = 0,\quad
0 \cdot \frac{1}{2} + 1 \cdot \frac{1}{2} + 1 \cdot \left(-\frac{1}{2}\right) = 0,
$$
即第一行为 $(1,0,0)$；同样计算第二、三行分别得 $(0,1,0)$ 与 $(0,0,1)$，故 $A_0A_0^{-1} = I_3$。

**第 3 问。** 由 $\det(A_0) = 2$，$\det(A_0^{-1}) = \dfrac{1}{2} = \dfrac{1}{\det A_0}$。又 $A_0^* = 2A_0^{-1}$，
$$
\det(A_0^*) = 2^3\det(A_0^{-1}) = 8 \cdot \frac{1}{2} = 4 = (\det A_0)^2,
$$
其中第一个等号用了行列式的数乘性质（[[ALG-THM-010]]）。$\blacksquare$

## 关键技巧

- **先判可逆再求逆**：先算 $\det A_t$；$\det A_t = 0$ 时求逆公式无意义，不能硬套。
- **对称结构用列和**：各行和相等时把其余列加到第 1 列提出公因子，再化上三角。
- **求逆公式要转置**：$A^{-1} = A^*/\det A$，其中 $(A^*)_{ij} = A_{ji}$；对称矩阵的伴随矩阵仍对称，可减少一半计算。
- **双重验证**：用 $AA^{-1} = I$ 与 $\det(A^{-1}) = 1/\det A$ 分别核对，能抓住符号与系数错误。

## 变式

- **变式 1**：求 $A_3^{-1}$。提示：$A_3 = 2I_3 + J$，其中 $J$ 是全 $1$ 矩阵；直接计算得 $A_3^{-1} = \dfrac{1}{2}I_3 - \dfrac{1}{10}J$。
- **变式 2**：一般地证明 $t \neq 1, -2$ 时 $A_t^{-1} = \dfrac{1}{t-1}I_3 - \dfrac{1}{(t-1)(t+2)}J$，并用 $t = 0$ 核对。
- **变式 3**：求 $t = 1$ 与 $t = -2$ 时 $\operatorname{rank} A_t$，并说明此时 $A_t$ 不可逆与秩的关系。

## 链接

- 演示定理：[[ALG-THM-017]] 矩阵可逆的充要条件（含求逆公式）
- 计算工具：[[ALG-THM-012]] 初等变换对行列式的影响、[[ALG-DEF-015]] 伴随矩阵
- 相关例题：[[ALG-EX-007]] 用伴随矩阵判定可逆并求逆
- 习题：[[ALG-PROB-006]] 伴随矩阵与逆矩阵
