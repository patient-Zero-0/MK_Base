---
title: "求线性变换的矩阵、核与像"
type: example
id: ALG-EX-015
subject: algebra
chapter: 05-linear-maps
tags:
  - 线性变换
  - 矩阵表示
  - 核与像
  - 秩-零化度
depends:
  - ALG-DEF-032
  - ALG-DEF-033
  - ALG-DEF-034
  - ALG-THM-036
  - ALG-THM-037
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.1、§5.2"
difficulty: 3
illustrates:
  - ALG-DEF-033
  - ALG-DEF-034
  - ALG-THM-036
  - ALG-THM-037
related:
  - ALG-EX-038
---

## 题目

设线性变换 $\varphi: \mathbb{R}^3 \to \mathbb{R}^3$ 定义为
$$
\varphi(x, y, z) = (x - y, y - z, x - z).
$$

1. 求 $\varphi$ 在标准基 $E = \{e_1, e_2, e_3\}$ 下的矩阵 $A$；
2. 求 $\ker \varphi$ 与 $\operatorname{im} \varphi$ 的基和维数，并验证秩-零化度定理；
3. 取 $\mathbb{R}^3$ 的基 $B = \{(1,1,1), (1,0,0), (0,1,0)\}$，求 $\varphi$ 在基对 $(B, E)$ 下的矩阵（定义域取基 $B$、陪域取标准基 $E$），并说明第一列为什么是零。

## 分析

先观察分量关系：第三个分量等于前两个分量之差，所以像空间至多二维。核的方程也由此简化：前两个方程 $x - y = 0$、$y - z = 0$ 已迫使 $x = y = z$，第三个方程自动成立。

第 3 问的关键是把"矩阵表示"理解为逐列记录像的坐标：第 $j$ 列是第 $j$ 个基向量的像在目标基下的坐标。基 $B$ 的第一个向量恰好落在核里，其像是零向量，所以第一列全为零；这与第 2 问的核相互印证。

## 解答

**解：**

**第 1 问。** 逐列计算基向量的像：
$$
\varphi(e_1) = (1, 0, 1), \quad \varphi(e_2) = (-1, 1, 0), \quad \varphi(e_3) = (0, -1, -1).
$$
把它们按列排成矩阵，得
$$
A = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 1 & 0 & -1 \end{pmatrix}.
$$

**第 2 问。** 解 $A x = 0$，即 $x - y = 0$、$y - z = 0$、$x - z = 0$。前两式给出 $x = y = z$，第三式自动成立，故
$$
\ker \varphi = \operatorname{span}\{(1, 1, 1)\}, \quad \dim \ker \varphi = 1.
$$
像由三个基向量的像张成。由 $\varphi(e_3) = -(\varphi(e_1) + \varphi(e_2))$ 知像等于 $\operatorname{span}\{\varphi(e_1), \varphi(e_2)\}$，而这两个向量线性无关，故 $\dim \operatorname{im} \varphi = 2$。验证：$\dim \mathbb{R}^3 = 3 = 1 + 2$。

**第 3 问。** 记 $\beta_1 = (1,1,1)$，$\beta_2 = (1,0,0)$，$\beta_3 = (0,1,0)$。目标基仍取标准基，各像的坐标就是自身：
$$
\varphi(\beta_1) = (0,0,0), \quad \varphi(\beta_2) = (1,0,1), \quad \varphi(\beta_3) = (-1,1,0).
$$
故
$$
[\varphi]_B = \begin{pmatrix} 0 & 1 & -1 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}.
$$
第一列为零，因为 $\beta_1$ 在核中。第 2、3 列线性无关，矩阵的秩为 $2$，与 $\dim \operatorname{im} \varphi = 2$ 一致。$\blacksquare$

## 关键技巧

- **先看分量关系再算秩**：分量关系直接给出矩阵列的相关性，比硬算行列式快。
- **核向量代回验证**：求出的核基向量代入原变换应为零，可排除解方程时的疏漏。
- **矩阵表示逐列求**：第 $j$ 列是第 $j$ 个定义域基向量的像在陪域基下的坐标。
- **核方向对应零列**：把核向量取作定义域基的第一个向量，第一列即为零。

## 变式

- **变式 1**：把 $\varphi$ 换成 $\varphi(x,y,z) = (x - y, y - z, z - x)$，重新求核、像的基与维数。
- **变式 2**：把第 3 问的定义域基换成 $B' = \{(1,1,1), (1,0,0), (0,0,1)\}$，求相应的矩阵，并说明哪些列发生变化、为什么。
- **变式 3**：证明：若 $\ker \varphi \neq \{0\}$，则可选取定义域的一组基，使 $\varphi$ 的矩阵含有零列。

## 链接

- 演示概念：[[ALG-DEF-033]] 矩阵表示、[[ALG-DEF-034]] 核与像
- 演示定理：[[ALG-THM-036]] 线性变换与矩阵一一对应、[[ALG-THM-037]] 秩-零化度定理
- 前置概念：[[ALG-DEF-032]] 线性变换
- 相关例题：[[ALG-EX-038]] 换基与相似不变量；相关习题：[[ALG-PROB-017]]
