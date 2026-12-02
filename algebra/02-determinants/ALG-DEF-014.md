---
title: "Vandermonde 行列式"
type: definition
id: ALG-DEF-014
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - Vandermonde
  - 多项式插值
depends:
  - ALG-DEF-010
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2"
difficulty: 2
related:
  - ALG-THM-013
  - ALG-EX-005
  - ALG-EX-020
corollaries: []
applications:
  - "数值分析：多项式插值问题存在唯一解等价于 Vandermonde 行列式非零"
  - "编码理论：Reed–Solomon 码用 Vandermonde 型矩阵构造生成矩阵与校验矩阵"
  - "密码学：Shamir 秘密共享用 Vandermonde 型方程组做 Lagrange 插值恢复秘密"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 定义陈述

设 $x_1, x_2, \ldots, x_n$ 是数域 $K$ 中的 $n$ 个数。**Vandermonde 行列式**定义为
$$
V_n(x_1, x_2, \ldots, x_n) = \det\begin{pmatrix}
1 & x_1 & x_1^2 & \cdots & x_1^{n-1} \\
1 & x_2 & x_2^2 & \cdots & x_2^{n-1} \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
1 & x_n & x_n^2 & \cdots & x_n^{n-1}
\end{pmatrix},
$$
即其第 $i$ 行是 $(1, x_i, x_i^2, \ldots, x_i^{n-1})$。由它确定的矩阵称为 **Vandermonde 矩阵**。

低阶情形：$V_1(x_1) = 1$，$V_2(x_1, x_2) = x_2 - x_1$，
$$
V_3(x_1, x_2, x_3) = \det\begin{pmatrix} 1 & x_1 & x_1^2 \\ 1 & x_2 & x_2^2 \\ 1 & x_3 & x_3^2 \end{pmatrix} = (x_2 - x_1)(x_3 - x_1)(x_3 - x_2).
$$

一般求值公式为
$$
V_n(x_1, \ldots, x_n) = \prod_{1 \leq i < j \leq n} (x_j - x_i),
$$
其证明见 [[ALG-THM-013]]。该公式说明：当且仅当 $x_1, \ldots, x_n$ 两两不同时 $V_n \neq 0$。

约定与记号说明：有的教材把幂次按列递增写成 $V_n = \det(x_i^{\,j-1})$（本文采用），有的按行递增，二者互为转置，行列式相同；也有教材采用降幂排列 $(x_i^{n-1}, \ldots, x_i, 1)$，此时展开式相差因子 $(-1)^{n(n-1)/2}$。引用公式时必须先看清排列约定。

## 与相近概念的区别

| 概念 | 关键差别 |
|---|---|
| Vandermonde 矩阵 | 由幂函数在点 $x_i$ 处取值排成的矩阵，本身是方阵 |
| Vandermonde 行列式 | 上述矩阵的行列式，等于点差的连乘积 |
| 广义 Vandermonde 型行列式 | 幂次有缺项或重复项，不能直接套求值公式（见 [[ALG-EX-005]]） |
| 范德蒙德插值 | 以 Vandermonde 非零为存在唯一性保证的构造性结论，是行列式的应用 |

Vandermonde 行列式与"幂次有缺项的广义形式"必须区分：例如把某一列换成更高次幂后，行列式不再等于简单点积，而需要用展开式或初等对称多项式重新计算。

## 直觉理解

把每个 $x_i$ 想象成一个"探针"，它的指纹是 $(1, x_i, x_i^2, \ldots, x_i^{n-1})$，即所有次数小于 $n$ 的幂函数在该点的取值。Vandermonde 行列式就是这 $n$ 个指纹排成的表格的行列式，它衡量这些指纹彼此"独立"的程度。

若两个点 $x_i = x_j$，则两行完全相同，行列式为零；两个点越接近，两行越相似，行列式越接近零。求值公式把这一直觉量化：行列式的大小等于所有点对距离 $(x_j - x_i)$ 的连乘积，任何一对点重合都会让整个乘积归零。

这也解释了它为何是多项式插值的"守门员"。给定 $n$ 个互不相同的点，要求一个次数小于 $n$ 的多项式经过这些点，等价于解一个以 Vandermonde 矩阵为系数矩阵的线性方程组。行列式非零保证解存在且唯一，这就是插值多项式唯一性的代数根源，具体例子见 [[ALG-EX-020]]。

## 链接

- 前置：[[ALG-DEF-010]] $n$ 阶行列式
- 求值公式：[[ALG-THM-013]] Vandermonde 行列式求值
- 例题：[[ALG-EX-005]]（广义 Vandermonde 型行列式）、[[ALG-EX-020]]（Vandermonde 与多项式插值）

## 跨专业应用

- **数值分析**：$n$ 个互异节点上的多项式插值存在唯一，等价于 Vandermonde 行列式非零；实际计算为避免 Vandermonde 系统病态，改用 Newton 差商或重心插值公式，但唯一性论证仍依赖行列式
- **编码理论**：Reed–Solomon 码以 Vandermonde 型矩阵作为校验矩阵，任意不同的求值点保证任意 $k$ 列线性无关，从而获得最大距离可分性，是磁盘阵列与二维码纠错的核心
- **密码学**：Shamir 门限秘密共享把秘密编码为次数 $t-1$ 的多项式常数项，分发 $x_i$ 处的值；恢复时用 Lagrange 插值，其唯一性由 Vandermonde 行列式非零保证
