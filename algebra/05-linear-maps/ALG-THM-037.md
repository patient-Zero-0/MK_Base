---
title: "秩-零化度定理"
type: theorem
id: ALG-THM-037
subject: algebra
chapter: 05-linear-maps
tags:
  - 秩
  - 零化度
  - 维数
  - 线性映射
depends:
  - ALG-DEF-034
  - ALG-DEF-026
  - ALG-THM-029
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.1"
difficulty: 3
related:
  - ALG-THM-036
  - ALG-DEF-035
  - ALG-THM-025
  - ALG-EX-015
corollaries: []
applications:
  - "微分方程：齐次线性方程组解空间的自由参数个数由秩-零化度确定"
  - "编码理论：线性分组码的维数等于码长减去校验矩阵的秩"
  - "控制理论：能控子空间与不可观子空间的维数关系是系统结构分析的基础"
---

## 条件

设 $V, W$ 是域 $F$ 上的线性空间，$V$ 有限维，$\varphi: V \to W$ 是线性映射。核与像的记号见 [[ALG-DEF-034]]，基与维数见 [[ALG-DEF-026]]。

## 结论

$$
\dim V = \dim \ker \varphi + \dim \operatorname{im} \varphi.
$$

其中 $\dim \ker \varphi$ 称为零化度，$\dim \operatorname{im} \varphi$ 称为 $\varphi$ 的秩。特别地，若 $\dim V = \dim W$，则 $\varphi$ 是单射当且仅当 $\varphi$ 是满射。

## 几何/直觉理解

线性映射把输入空间的 $n$ 个方向分成两类：被压成零的方向（核），和映射后仍然独立的方向（像）。核越大，像越小，两者互补，加起来恰好是输入空间的维数。以投影 $P(x, y, z) = (x, y, 0)$ 为例，$z$ 轴被压成零（核的维数为 $1$），$xy$ 平面被保留（像的维数为 $2$），而 $1 + 2 = 3$。

## 证明

**证明：** 设 $r = \dim \ker \varphi$。取核的一组基 $u_1, \ldots, u_r$，由基扩充定理（[[ALG-THM-029]]）扩充为 $V$ 的基
$$
u_1, \ldots, u_r, v_{r+1}, \ldots, v_n, \qquad n = \dim V.
$$

先证像由 $\varphi(v_{r+1}), \ldots, \varphi(v_n)$ 张成。任给 $w = \varphi(v) \in \operatorname{im} \varphi$，把 $v$ 按上述基展开为 $v = \sum_{i=1}^{r} a_i u_i + \sum_{j=r+1}^{n} b_j v_j$。由线性性，
$$
w = \sum_{i=1}^{r} a_i \varphi(u_i) + \sum_{j=r+1}^{n} b_j \varphi(v_j) = \sum_{j=r+1}^{n} b_j \varphi(v_j),
$$
因为 $\varphi(u_i) = 0$，故这些像张成 $\operatorname{im} \varphi$。

再证它们线性无关。设 $\sum_{j=r+1}^{n} b_j \varphi(v_j) = 0$，则 $\varphi\left(\sum_j b_j v_j\right) = 0$，即 $\sum_j b_j v_j \in \ker \varphi$，可写成 $\sum_i a_i u_i$。于是
$$
\sum_{i=1}^{r} (-a_i) u_i + \sum_{j=r+1}^{n} b_j v_j = 0,
$$
由 $u_1, \ldots, u_r, v_{r+1}, \ldots, v_n$ 线性无关，所有系数为零，特别 $b_j = 0$。故 $\varphi(v_{r+1}), \ldots, \varphi(v_n)$ 是 $\operatorname{im} \varphi$ 的一组基，$\dim \operatorname{im} \varphi = n - r$，相加即得所要等式。$\blacksquare$

## 常见错误

- ✗ 把定义域写成陪域，认为 $\dim \ker \varphi + \dim \operatorname{im} \varphi = \dim W$。反例：零映射 $\varphi: F^2 \to F^3$ 的核维数为 $2$、像维数为 $0$，和为 $2$，等于 $\dim V$ 而不是 $\dim W = 3$。
- ✗ 用“全体基向量的像”当作像的基。反例：投影 $P(x, y, z) = (x, y, 0)$ 把标准基映为 $e_1, e_2, 0$，三个像中只有两个线性无关；应先去掉核方向，或取像向量组的极大无关组。
- ✗ 认为定理只对线性变换（$V = W$）成立。反例：$\varphi: \mathbb{R}^2 \to \mathbb{R}^3$，$(x, y) \mapsto (x, y, 0)$ 的核为零、像的维数为 $2$，等式照常成立。

## 推论与应用

- 单射判据：$\varphi$ 单射当且仅当 $\ker \varphi = \{0\}$，当且仅当 $\operatorname{rank} \varphi = \dim V$。
- 满射判据：$\dim V = \dim W$ 时单射与满射等价；对方阵而言，可逆当且仅当秩为 $n$（[[ALG-THM-017]]）。
- 矩阵形式：$n$ 个未知数的齐次方程组 $Ax = 0$ 的解空间维数为 $n - \operatorname{rank} A$（[[ALG-THM-025]]）。
- 典型计算：[[ALG-EX-015]] 中求核、像并验证维数等式。

## 链接

- 前置：[[ALG-DEF-034]] 核与像、[[ALG-DEF-026]] 基与维数
- 证明工具：[[ALG-THM-029]] 基扩充定理
- 后续：[[ALG-DEF-035]] 特征子空间、[[ALG-THM-036]] 矩阵表示
- 相关：[[ALG-THM-025]] 齐次解空间维数、[[ALG-THM-023]] 秩的性质

## 跨专业应用

- **微分方程**：齐次线性方程组的解空间就是矩阵的核，通解中自由参数的个数等于零化度。
- **编码理论**：线性分组码常定义为校验矩阵 $H$ 的零空间，码的维数等于 $n - \operatorname{rank} H$，即信息位与校验位的分配。
- **控制理论**：能控子空间是能控性映射的像，不可观子空间是能观性映射的核，两者维数由秩-零化度联系，这是 Kalman 秩判据的结构基础。
