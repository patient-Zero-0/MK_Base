---
title: "不变子空间、最小多项式与 Jordan 标准形"
type: definition
id: ALG-DEF-039
subject: algebra
chapter: 05-linear-maps
tags:
  - 不变子空间
  - 最小多项式
  - Jordan标准形
depends:
  - ALG-DEF-035
  - ALG-DEF-036
  - ALG-DEF-024
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.5–§5.6"
difficulty: 4
related:
  - ALG-DEF-038
  - ALG-THM-042
  - ALG-THM-043
corollaries:
  - ALG-THM-042
  - ALG-THM-043
applications:
  - "线性微分方程：矩阵指数由 Jordan 分解给出，每块贡献多项式乘指数型项"
  - "动力系统：不变子空间对应可解耦的子系统，最小多项式给出矩阵幂递推"
  - "数值线性代数：Jordan 块越大，特征值对扰动越敏感，会分裂"
---

## 定义陈述

### 不变子空间

设 $\varphi: V \to V$ 是线性变换，$W$ 是 $V$ 的子空间（[[ALG-DEF-024]]）。若 $\varphi(W) \subseteq W$，则称 $W$ 是 $\varphi$ 的**不变子空间**（invariant subspace）；一维不变子空间恰由特征向量张成（[[ALG-DEF-035]]）。

### 最小多项式

设 $A$ 是域 $F$ 上的 $n$ 阶方阵。使 $p(A) = 0$ 的多项式称为 $A$ 的**零化多项式**；次数最低的首一多项式称为 $A$ 的**最小多项式**（minimal polynomial），记作 $m_A(\lambda)$。由 Cayley–Hamilton 定理，特征多项式是零化多项式，故最小多项式存在（[[ALG-THM-041]]）；带余除法给出 $m_A$ 整除一切零化多项式，也与 $\chi_A$ 同根（[[ALG-THM-042]]）。

### Jordan 标准形

设 $A$ 是域 $F$ 上的 $n$ 阶方阵，$\chi_A$ 在 $F$ 上完全分解。若存在可逆矩阵 $P$，使 $P^{-1} A P$ 为若干 **Jordan 块** $J_s(\lambda)$ 的分块对角矩阵，其中 $J_s(\lambda)$ 的对角元全为 $\lambda$、紧邻主对角线上方的斜线全为 1、其余元素全为 0，则称该分块对角阵为 $A$ 的 **Jordan 标准形**（Jordan canonical form），不计块的排列次序它由 $A$ 在相似意义下唯一确定（[[ALG-THM-043]]）。

## 与相近概念的区别

| 概念 | 关键差别 |
|---|---|
| 不变子空间 | 只要求 $\varphi(W) \subseteq W$，可以是任意维数 |
| 特征子空间 | 特殊的不变子空间 $E_\lambda = \ker(\varphi - \lambda I)$，维数即几何重数 |
| 零化多项式 | 任何使 $p(A) = 0$ 的多项式；最小多项式整除其中每一个，也整除特征多项式（[[ALG-THM-042]]） |
| 可对角化 | Jordan 标准形全由一阶块组成（[[ALG-DEF-038]]） |

三个概念由空间分解串起：特征子空间是最易识别的不变子空间，但不变子空间未必是特征子空间，如平面旋转 $90^\circ$ 的全空间不变却无一维不变子空间。最小多项式记录块能拆多细：$(\lambda - \lambda_i)$ 在 $m_A$ 中的指数等于最大 Jordan 块阶数，故 $m_A$ 无重根当且仅当所有块一阶。

## 直觉理解

不变子空间是变换"关起门来"的区域：进去的向量不会跑出来。找到它就把大问题切成互不干扰的两块；Jordan 标准形是反复寻找不变子空间、直到不能细分的终点。

最小多项式是变换的"最短归零指令"：特征多项式也是归零指令，但通常不是最短的，最小多项式去掉多余重数。两者根集相同，差别在重数，而重数恰刻画特征方向有多缺。Jordan 块记录这种缺失：$J_s(\lambda)$ 把第 $i$ 个基向量送成自身的 $\lambda$ 倍加上前一个向量，链首是特征向量，其余称为广义特征向量。

## 链接

- 前置：[[ALG-DEF-024]] 子空间、[[ALG-DEF-035]] 特征值与特征向量、[[ALG-DEF-036]] 特征多项式
- 核心定理：[[ALG-THM-041]] Cayley–Hamilton、[[ALG-THM-042]] 最小多项式、[[ALG-THM-043]] Jordan 标准形
- 相关与计算：[[ALG-DEF-038]]、[[ALG-THM-044]]、[[ALG-EX-017]]、[[ALG-PROB-020]]

## 跨专业应用

- **线性微分方程**：$\dot{x} = A x$ 的解为 $x(t) = \mathrm{e}^{At} x_0$，Jordan 分解给出 $P \mathrm{e}^{Jt} P^{-1}$，每块贡献 $t^{k}\mathrm{e}^{\lambda t}$ 型项，这是共振与多项式增长的根源。
- **动力系统**：不变子空间对应可解耦的子系统；离散系统 $x_{k+1} = A x_k$ 的矩阵幂满足最小多项式给出的线性递推。
- **数值线性代数**：阶数为 $k$ 的 Jordan 块在扰动下可分裂成量级为 $\varepsilon^{1/k}$ 的特征值，块越大条件数越差。
