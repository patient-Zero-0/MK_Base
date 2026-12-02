---
title: "线性变换与矩阵一一对应"
type: theorem
id: ALG-THM-036
subject: algebra
chapter: 05-linear-maps
tags:
  - 线性变换
  - 矩阵表示
  - 同构
depends:
  - ALG-DEF-032
  - ALG-DEF-033
  - ALG-DEF-027
  - ALG-DEF-030
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.2"
difficulty: 3
related:
  - ALG-DEF-028
  - ALG-THM-032
  - ALG-DEF-037
  - ALG-EX-015
corollaries:
  - ALG-THM-038
applications:
  - "控制理论：状态空间方程的系统矩阵是状态线性变换在给定基下的矩阵"
  - "计算机图形：几何变换被编码为矩阵，变换复合对应矩阵乘法"
  - "数值线性代数：矩阵乘法结合律是映射复合结合律的坐标翻译"
---

## 条件

设 $V, W$ 是域 $F$ 上的有限维线性空间，$\dim V = n$，$\dim W = m$，固定基 $B = \{v_1, \ldots, v_n\}$ 与 $B' = \{w_1, \ldots, w_m\}$。记号见 [[ALG-DEF-032]]、[[ALG-DEF-033]]、[[ALG-DEF-027]]。

## 结论

1. $\Phi: \operatorname{Hom}(V, W) \to F^{m \times n}$，$\Phi(\varphi) = [\varphi]_{B, B'}$ 是线性同构，故 $\dim \operatorname{Hom}(V, W) = mn$；每个线性映射对应唯一一个矩阵，每个矩阵也对应唯一一个线性映射。
2. 复合对应乘法：对 $\varphi: U \to V$、$\psi: V \to W$ 及相应基 $B_U, B_V, B_W$，有 $[\psi \circ \varphi]_{B_U, B_W} = [\psi]_{B_V, B_W}[\varphi]_{B_U, B_V}$。
3. 坐标形式：对任意 $v \in V$，有 $[\varphi(v)]_{B'} = [\varphi]_{B, B'}[v]_{B}$。

## 几何/直觉理解

选基就是给空间安装坐标系；线性映射把基向量送到哪里，整个映射就被完全决定，所以矩阵是变换的“说明书”，第 $j$ 列正是第 $j$ 个基向量像的坐标。矩阵乘法不是人为约定，而是“先做 $\varphi$ 再做 $\psi$”这一几何操作的算术翻译，复合的顺序对应乘法的顺序。换基时矩阵变成相似矩阵（[[ALG-DEF-037]]），但变换本身没变——这正是把几何问题代数化的枢纽。

## 证明

**证明：** 先证 $\Phi$ 线性。矩阵 $[a\varphi + b\psi]_{B, B'}$ 的第 $j$ 列是 $(a\varphi + b\psi)(v_j)$ 在 $B'$ 下的坐标，等于 $a[\varphi(v_j)]_{B'} + b[\psi(v_j)]_{B'}$，故 $\Phi(a\varphi + b\psi) = a\Phi(\varphi) + b\Phi(\psi)$。

单射：若 $[\varphi]_{B, B'} = [\psi]_{B, B'}$，则两者在每个基向量 $v_j$ 上取值相同；$V$ 中每个向量都是基向量的线性组合，而线性映射保持线性组合（[[ALG-DEF-032]]），故 $\varphi = \psi$。

满射：任给 $A = (a_{ij}) \in F^{m \times n}$，令 $\varphi(v_j) = \sum_{i=1}^{m} a_{ij} w_i$，再按线性性扩充到 $V$：$\varphi\left(\sum_j x_j v_j\right) = \sum_j x_j \varphi(v_j)$。由坐标唯一性，定义合理；它保持加法与数乘，是线性映射，且按定义 $[\varphi]_{B, B'} = A$。结合单射，$\Phi$ 是双射。

复合：对 $B_U$ 中的基向量 $u_j$，由坐标形式得
$$
[(\psi \circ \varphi)(u_j)]_{B_W} = [\psi]_{B_V, B_W} [\varphi]_{B_U, B_V} e_j,
$$
右端恰是乘积矩阵的第 $j$ 列；两个矩阵在各 $u_j$ 上作用相同，故相等。于是 $\Phi$ 是保持复合的线性同构。$\blacksquare$

## 常见错误

- ✗ 认为矩阵表示与基无关。反例：恒等变换在标准基下是 $I$，在另一组基下是过渡矩阵的逆（[[ALG-DEF-028]]、[[ALG-THM-032]]）；正确说法是同一变换在不同基下的矩阵彼此相似。
- ✗ 把复合的乘法顺序写反，写成 $[\varphi][\psi]$。反例：$[\varphi] = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$、$[\psi] = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ 时两个乘积不相等；先作用的变换应写在乘积右边。
- ✗ 认为同维空间之间的线性映射都可逆。反例：零映射的矩阵是零矩阵，不可逆；一一对应说的是变换全体与矩阵全体一一对应，不是每个映射都可逆。

## 推论与应用

- 取 $V = W$ 得 $\dim \operatorname{End}(V) = n^2$，这是用矩阵研究线性变换的维数依据。
- 同一线性变换在不同基下的矩阵相似（[[ALG-DEF-037]]），相似不变量由此获得坐标无关的意义（[[ALG-THM-038]]）。
- 求核与像化归为解齐次方程组，求复合化归为矩阵乘法，典型计算见 [[ALG-EX-015]]。

## 链接

- 前置：[[ALG-DEF-032]] 线性映射、[[ALG-DEF-033]] 矩阵表示、[[ALG-DEF-027]] 坐标
- 换基：[[ALG-DEF-028]] 过渡矩阵、[[ALG-THM-032]] 坐标变换公式
- 后续：[[ALG-THM-037]] 秩-零化度、[[ALG-DEF-037]] 相似矩阵、[[ALG-THM-038]] 相似不变量

## 跨专业应用

- **控制理论**：状态变量换基时系统矩阵变成相似矩阵，能控性、能观性、稳定性等性质与基无关，正是相似不变量的物理含义。
- **计算机图形**：旋转、缩放、投影编码为矩阵，多个变换依次作用对应矩阵连乘；矩阵乘法不可交换正对应变换顺序不同结果不同。
- **数值线性代数**：矩阵乘法的结合律来自映射复合的结合律，是分块矩阵算法与快速矩阵乘法的代数依据。
