---
title: "Jordan 标准形的存在与唯一"
type: theorem
id: ALG-THM-043
subject: algebra
chapter: 05-linear-maps
tags:
  - Jordan标准形
  - 存在性
  - 唯一性
depends:
  - ALG-DEF-039
  - ALG-THM-042
  - ALG-THM-003
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.6"
difficulty: 5
related:
  - ALG-THM-040
  - ALG-THM-041
  - ALG-THM-044
  - ALG-EX-017
corollaries: []
applications:
  - "微分方程：矩阵指数 exp(At) 的显式表达式由 Jordan 标准形给出"
  - "控制理论：Jordan 形把系统分解为解耦的模态链"
---

## 条件

设 $A$ 是 $n$ 阶复方阵（或 $\chi_A$ 在域 $F$ 上分解为一次因式之积）。**Jordan 块** $J_m(\lambda)$ 是 $m$ 阶矩阵，主对角线全为 $\lambda$，紧邻主对角线上方的元素全为 $1$，其余元素为 $0$；**Jordan 标准形**是若干 Jordan 块的块对角矩阵。记号见 [[ALG-DEF-039]]。

## 结论

1. 存在性：存在可逆矩阵 $P$ 使 $P^{-1} A P$ 为 Jordan 标准形 $J = \operatorname{diag}(J_{m_1}(\lambda_1), \ldots, J_{m_k}(\lambda_k))$。
2. 唯一性：不计块的排列次序，$J$ 由 $A$ 唯一决定。
3. 结构参数：对角元为 $\lambda_i$ 的块的总阶数等于 $\lambda_i$ 的代数重数 $m_i$；块个数等于几何重数 $\dim E_{\lambda_i}$；阶数至少为 $k$ 的块个数等于 $\dim\ker(A - \lambda_i I)^k - \dim\ker(A - \lambda_i I)^{k-1}$；最大块的阶数等于 $\lambda_i$ 在最小多项式中的重数（[[ALG-THM-042]]）。
4. $A$ 可对角化当且仅当所有块都是 $1$ 阶（[[ALG-THM-040]]）。

## 几何/直觉理解

Jordan 标准形是“最佳近似对角化”。特征向量不够时，沿每个特征方向接一条链 $x_1, \ldots, x_m$：$x_1$ 是特征向量，$(A - \lambda I)x_j = x_{j-1}$（$j \ge 2$）。在这条链上，$A$ 的作用就是“伸缩 $\lambda$ 倍”再加“沿链前移一格”（幂零部分）。一个 Jordan 块对应一条链，块的大小就是链长；对角化是每条链长都为 $1$ 的特例，链越长说明广义特征向量越“深层”。

## 证明

**证明思路：** 完整证明见丘维声《高等代数》第3版 §5.6，分三步。

(1) 广义特征子空间分解。把最小多项式分解为 $m_A(t) = \prod_{i=1}^{s}(t - \lambda_i)^{r_i}$，令 $p_i(t) = m_A(t)/(t - \lambda_i)^{r_i}$。各 $p_i$ 互素，故存在 $g_i$ 使 $\sum_i g_i p_i = 1$（[[ALG-THM-003]]）。对任意 $v$，
$$
v = \sum_i g_i(A) p_i(A) v,
$$
且 $(A - \lambda_i I)^{r_i} g_i(A) p_i(A)v = g_i(A)m_A(A)v = 0$，故 $g_i(A)p_i(A)v \in V_i = \ker(A - \lambda_i I)^{r_i}$。又若 $\sum_i v_i = 0$（$v_i \in V_i$），作用 $p_j(A)$ 得 $p_j(A)v_j = 0$；而 $p_j(A)$ 在 $V_j$ 上是 $\mu I$ 加幂零，其中 $\mu = \prod_{i \neq j}(\lambda_j - \lambda_i)^{r_i} \neq 0$，故可逆，得 $v_j = 0$。于是 $V = \bigoplus_i V_i$，且在 $V_i$ 上 $A = \lambda_i I + N_i$，$N_i$ 幂零。

(2) 幂零算子的 Jordan 形。对幂零算子 $N$ 归纳：取 $x$ 使 $N^r x \neq 0$、$N^{r+1}x = 0$，则 $x, Nx, \ldots, N^r x$ 线性无关，张成循环子空间 $C$，$N$ 在 $C$ 上的矩阵恰为一个 Jordan 块。幂零算子下不变子空间存在不变补空间（对子空间维数归纳，教材引理），故对补空间继续归纳即得 $N$ 的 Jordan 形。

(3) 唯一性。记 $r_k = \dim\ker(A - \lambda_i I)^k$，它为相似不变量（[[ALG-THM-038]]）。对单个块有 $\dim\ker(J_m(\lambda) - \lambda I)^k = \min(k, m)$，故阶数至少为 $k$ 的块个数等于 $r_k - r_{k-1}$，于是所有块由 $A$ 唯一确定，$J$ 不计排列唯一。$\blacksquare$

## 常见错误

- ✗ 认为特征值全相同则 Jordan 形就是对角阵。反例：$J_2(1) = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ 不可对角化；特征多项式相同不代表 Jordan 形相同。
- ✗ 认为任何实矩阵都有实 Jordan 标准形。反例：旋转矩阵在实数域上没有实特征值，Jordan 理论需先到复数域讨论。

## 推论与应用

- 矩阵幂与矩阵函数：若 $A = P J P^{-1}$，则 $A^k = P J^k P^{-1}$；矩阵指数 $e^{At} = P e^{Jt} P^{-1}$ 的每个块含 $t^j e^{\lambda t}$ 项，解释解的模态与多项式增长（[[CROSS-006]]）。
- 线性微分方程组 $\dot{x} = Ax$ 的解由 Jordan 结构直接写出；差分系统的长期行为由特征值的模与块大小共同决定。
- 可对角化时 Jordan 形就是对角阵（[[ALG-THM-040]]）；实对称矩阵情形只剩实对角阵（[[ALG-THM-044]]）；是否可对角化可用最小多项式判断（[[ALG-THM-042]]）。
- 典型：[[ALG-EX-017]]、[[ALG-PROB-020]]。

## 链接

- 前置：[[ALG-DEF-039]] Jordan 标准形与最小多项式、[[ALG-THM-042]] 最小多项式、[[ALG-THM-040]] 可对角化
- 工具：[[ALG-THM-003]] 辗转相除与 Bézout 等式、[[ALG-THM-038]] 相似不变量
- 相关：[[ALG-EX-017]]、[[ALG-PROB-020]]、[[CROSS-006]] 矩阵指数与线性微分方程组

## 跨专业应用

- **常微分方程组**：$\dot{x} = Ax$ 的解为 $x(t) = e^{At}x_0$；Jordan 形给出 $e^{At}$ 的块结构，每块含 $t^j e^{\lambda t}$，直接解释解的模态与多项式增长（[[CROSS-006]]）。
- **控制理论**：状态空间系统的 Jordan 形把系统分解为解耦的模态链，用于能控能观性分析与反馈设计。
- **数值计算**：矩阵函数算法基于 Schur 或 Jordan 结构；Jordan 块对扰动敏感，数值上多用 Schur 分解，但稳定性分析仍以 Jordan 形为语言。
