---
title: "可对角化充要条件"
type: theorem
id: ALG-THM-040
subject: algebra
chapter: 05-linear-maps
tags:
  - 可对角化
  - 充要条件
  - 几何重数
  - 代数重数
depends:
  - ALG-DEF-038
  - ALG-DEF-035
  - ALG-DEF-036
  - ALG-THM-039
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4"
difficulty: 4
related:
  - ALG-THM-038
  - ALG-THM-042
  - ALG-THM-043
  - ALG-THM-044
corollaries:
  - ALG-THM-044
applications:
  - "数据科学：PCA 对协方差矩阵作特征分解，对角化给出互不相关的主成分坐标"
  - "动力系统：可对角化时线性递推解耦为各特征值的独立标量递推"
---

## 条件

设 $A$ 是域 $F$ 上的 $n$ 阶方阵，且 $\chi_A(\lambda)$ 在 $F$ 上分解为一次因式之积（复数域上自动成立）。设 $\lambda_1, \ldots, \lambda_s$ 是全部互异特征值，$\lambda_i$ 的**代数重数** $m_i$ 是它在 $\chi_A$ 中的重数，**几何重数** $g_i = \dim E_{\lambda_i} = \dim \ker(A - \lambda_i I)$。可对角化的定义见 [[ALG-DEF-038]]。

## 结论

以下命题等价：

1. $A$ 可对角化，即存在可逆 $P$ 使 $P^{-1} A P = \operatorname{diag}(\lambda_1, \ldots, \lambda_n)$；
2. 对每个 $i$ 都有 $g_i = m_i$；
3. $\sum_{i=1}^{s} g_i = n$；
4. $V = E_{\lambda_1} \oplus \cdots \oplus E_{\lambda_s}$。

此外，总有 $g_i \le m_i$；若 $A$ 有 $n$ 个互异特征值，则必可对角化（充分条件，非必要）。

## 几何/直觉理解

特征多项式给每个特征值分配 $m_i$ 个“名额”，几何重数 $g_i$ 则是该特征值实际提供的独立特征方向数。可对角化要求每个特征值的名额恰好坐满：$g_i = m_i$。若某个重根名额多于方向，就缺少方向，只能靠 Jordan 块接链来补（[[ALG-THM-043]]）。例如 $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ 的 $m = 2$ 但 $g = 1$，缺一个方向，不可对角化；而 $I_2$ 的 $m = g = 2$，可对角化。

## 证明

**证明：** 记 $E_i = E_{\lambda_i}$。

(1) 证明 $g_i \le m_i$。取 $E_i$ 的基 $u_1, \ldots, u_{g_i}$，由基扩充定理（[[ALG-THM-029]]）扩充为 $V$ 的基。在此基下 $A$ 的矩阵为分块上三角
$$
\begin{pmatrix} \lambda_i I_{g_i} & * \\ 0 & B \end{pmatrix},
$$
因为每个 $u_j$ 满足 $A u_j = \lambda_i u_j$。由分块上三角行列式（[[ALG-THM-011]]）得 $\chi_A(t) = (t - \lambda_i)^{g_i} \chi_B(t)$，故 $g_i \le m_i$。又各 $E_i$ 之和为直和（[[ALG-THM-039]]），故 $\sum_i g_i \le n$，而 $\sum_i m_i = n$。

(2) 若 $A$ 可对角化，则存在由特征向量组成的基；按特征值分组后，属于 $\lambda_i$ 的基向量张成 $E_i$，个数为 $g_i$，故 $n = \sum_i g_i$。与 $\sum_i m_i = n$ 及 $g_i \le m_i$ 比较，得每个 $g_i = m_i$。

(3) 反之，若每个 $g_i = m_i$，则 $\sum_i g_i = n$。分别取各 $E_i$ 的基，由 [[ALG-THM-039]] 的直和形式，这些基向量合并后线性无关，共有 $n$ 个，构成由特征向量组成的基，故 $A$ 可对角化。

(4) 条件 3 是取维数：$\dim\left(\sum_i E_i\right) = \sum_i g_i$。由直和判定（[[ALG-THM-031]]），$\sum_i E_i$ 是直和且等于 $V$ 当且仅当 $\sum_i g_i = n$，故条件 3、4 与 2 等价。若有 $n$ 个互异特征值，则每个 $m_i = 1$，又每个特征值至少有一个特征向量故 $g_i \ge 1$，于是 $g_i = m_i$，必可对角化。$\blacksquare$

## 常见错误

- ✗ 认为有重特征值就不可对角化。反例：$I_2$ 的特征值 $1$ 的代数重数为 $2$，几何重数也为 $2$，可对角化；判断依据是 $g_i = m_i$，不是重数是否为 $1$。
- ✗ 认为特征多项式可分解为一次因式就可对角化。反例：$A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ 的 $\chi = (\lambda - 2)^2$ 可分解，但 $g = 1$、$m = 2$，不可对角化。
- ✗ 把“特征值按重数共 $n$ 个”当成“有 $n$ 个线性无关特征向量”。反例同上：特征值 $2$ 出现两次，却只有一个线性无关的特征向量。

## 推论与应用

- 判别步骤：分解 $\chi_A$；对每个重根计算 $\dim \ker(A - \lambda_i I) = n - \operatorname{rank}(A - \lambda_i I)$；与代数重数比较。单根自动满足，只需检查重根。
- 可对角化时 $A = P D P^{-1}$，故 $A^k = P D^k P^{-1}$，矩阵幂与线性递推可解，如斐波那契数列（[[ALG-EX-018]]）。
- 实对称矩阵必可正交对角化（[[ALG-THM-044]]）；不可对角化时用 Jordan 标准形（[[ALG-THM-043]]），或用最小多项式判定（[[ALG-THM-042]]）。
- 典型：[[ALG-EX-016]]、[[ALG-PROB-018]]。

## 链接

- 前置：[[ALG-DEF-038]] 可对角化、[[ALG-THM-039]] 特征向量无关、[[ALG-DEF-036]] 特征多项式
- 后续：[[ALG-THM-044]] 谱定理、[[ALG-THM-042]] 最小多项式判据、[[ALG-THM-043]] Jordan 标准形
- 相关：[[ALG-THM-038]] 相似不变量、[[ALG-EX-016]]、[[ALG-PROB-018]]

## 跨专业应用

- **动力系统**：离散线性系统 $x_{k+1} = A x_k$ 可对角化时解耦为 $n$ 个独立标量递推 $x_i(k) = \lambda_i^k x_i(0)$，长期行为由特征值的模决定。
- **数据科学**：PCA 对协方差矩阵（实对称，必可对角化）作特征分解，主成分就是对角化后的坐标方向。
- **马尔可夫链与矩阵幂**：对角化把 $A^k$ 的计算化为特征值幂，是 PageRank、差分方程求解的标准手段。
