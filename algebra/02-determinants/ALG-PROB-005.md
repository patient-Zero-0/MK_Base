---
title: "三对角行列式的递推计算"
type: problem
id: ALG-PROB-005
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 三对角
  - 递推
depends:
  - ALG-THM-010
  - ALG-THM-011
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.3 习题"
difficulty: 4
tests:
  - ALG-THM-011
  - ALG-THM-010
related:
  - ALG-THM-013
---

## 题目

设 $b c \neq 0$，计算 $n$ 阶三对角行列式（$n \geq 2$）
$$
D_n = \det\begin{pmatrix}
a & b & 0 & \cdots & 0 \\
c & a & b & \ddots & \vdots \\
0 & c & a & \ddots & 0 \\
\vdots & \ddots & \ddots & \ddots & b \\
0 & \cdots & 0 & c & a
\end{pmatrix}.
$$

1. 建立 $D_n$ 的递推关系并求通项公式；
2. 取 $a = 2$、$b = c = -1$，求 $D_n$，并直接验证 $n = 3$ 的情形。

## 提示

<details><summary>点击展开提示</summary>

- 按第 1 行展开（[[ALG-THM-011]]）：第二个余子式再按第 1 列展开，恰好是 $D_{n-2}$。
- 由此得二阶常系数递推，解特征方程 $t^2 - at + bc = 0$，按两根是否相等分别讨论。
- 第 2 问中特征方程有重根，通项含因子 $n+1$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：** 按第 1 行展开，第一项为 $aD_{n-1}$；第二项的余子式再按第 1 列展开后为 $cD_{n-2}$，故
$$
D_n = aD_{n-1} - bcD_{n-2}, \qquad D_0 = 1,\quad D_1 = a.
$$
设 $\alpha, \beta$ 是特征方程 $t^2 - at + bc = 0$ 的两根，则 $\alpha + \beta = a$，$\alpha\beta = bc$。

若 $\alpha \neq \beta$，令 $D_n = A\alpha^n + B\beta^n$，由 $D_0 = 1$、$D_1 = a$ 解得 $A = \dfrac{\alpha}{\alpha - \beta}$、$B = -\dfrac{\beta}{\alpha - \beta}$，故
$$
D_n = \frac{\alpha^{n+1} - \beta^{n+1}}{\alpha - \beta}.
$$
若 $\alpha = \beta = \dfrac{a}{2}$，令 $D_n = (A + Bn)\alpha^n$，由同样初值得 $A = B = 1$，故 $D_n = (n+1)\alpha^n$。

第 2 问中 $a = 2$、$bc = 1$，特征方程为 $(t-1)^2 = 0$，取 $\alpha = 1$ 得 $D_n = n+1$。由 $D_2 = 3$ 得 $D_3 = 2D_2 - D_1 = 6 - 2 = 4 = 3 + 1$，与公式一致。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-011]]：按行（列）展开实现降阶
- 三对角行列式的递推建模与初值确定
- 二阶常系数线性递推的通项公式（含重根情形）

## 链接

- 前置：[[ALG-THM-010]] 行列式基本性质、[[ALG-THM-011]] 按行（列）展开
- 相关：[[ALG-THM-013]] Vandermonde 行列式（同类求值技巧）
- 综合练习：[[ALG-PROB-022]] 行列式计算综合
