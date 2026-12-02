---
title: "实对称矩阵正交对角化（谱定理）"
type: theorem
id: ALG-THM-044
subject: algebra
chapter: 05-linear-maps
tags:
  - 实对称矩阵
  - 正交对角化
  - 谱定理
depends:
  - ALG-THM-040
  - ALG-THM-039
  - ALG-THM-007
  - ALG-THM-024
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.4"
difficulty: 4
related:
  - ALG-DEF-035
  - ALG-DEF-036
  - CROSS-007
  - CROSS-002
corollaries: []
applications:
  - "数据科学：PCA 对协方差矩阵正交对角化，特征向量即主成分方向"
  - "量子力学：自伴算子的谱定理保证实特征值与正交本征态"
---

## 条件

设 $A$ 是 $n$ 阶实对称矩阵，即 $A^{\top} = A$ 且元素全为实数；$\mathbb{R}^n$ 取标准内积。$Q$ 称为正交矩阵，指 $Q^{\top}Q = I$。

## 结论

1. 存在正交矩阵 $Q$ 与实对角矩阵 $D = \operatorname{diag}(\lambda_1, \ldots, \lambda_n)$，使 $Q^{\top} A Q = D$，等价地 $A = Q D Q^{\top}$，其中 $Q$ 的列是 $A$ 的一组标准正交特征向量。
2. $A$ 的特征值全为实数。
3. 不同特征值的特征向量互相正交；每个特征子空间都有标准正交基。
4. 谱分解：$A = \sum_{i=1}^{s} \lambda_i P_i$，其中 $P_i$ 是到特征子空间 $E_{\lambda_i}$ 的正交投影，满足 $P_i P_j = 0$（$i \neq j$）且 $\sum_i P_i = I$。

## 几何/直觉理解

对称变换不会把互相垂直的主方向扭歪：把圆压成椭圆后，椭圆的长短轴依旧互相垂直。谱定理说，总能找到一组标准正交的“主轴”，$A$ 在每个主轴方向上只是伸缩 $\lambda_i$ 倍。对比一般矩阵：旋转矩阵没有实特征方向，可对角化的非对称矩阵其不同特征值的特征向量也未必正交。对称性 $(Ax) \cdot y = x \cdot (Ay)$ 是关键，它保证不同特征方向自动正交，从而得到标准正交的特征向量基。

## 证明

**证明：** (1) 特征值为实数。设 $A z = \lambda z$，$z \in \mathbb{C}^n$ 非零。由 $A$ 实对称，$z^{*} A z$ 是实数（它等于自身的共轭转置）；又 $z^{*} A z = \lambda z^{*} z$，而 $z^{*} z > 0$ 为实数，故 $\lambda$ 为实数。

(2) 有实特征向量。$\chi_A$ 是 $n$ 次实系数多项式，由代数基本定理（[[ALG-THM-007]]）在复数域中有根，由 (1) 该根为实数；于是 $(A - \lambda I)x = 0$ 是实系数齐次方程组，有非零实解（[[ALG-THM-024]]），单位化得 $u_1$。

(3) 对 $n$ 归纳。$n = 1$ 显然。设 $n \ge 2$，取单位特征向量 $u_1$，$A u_1 = \lambda_1 u_1$，令 $U = \{x \mid u_1^{\top} x = 0\}$。则 $\dim U = n - 1$，且 $U$ 是 $A$-不变的：对 $x \in U$，
$$
(Ax)^{\top} u_1 = x^{\top} A^{\top} u_1 = x^{\top} A u_1 = \lambda_1 x^{\top} u_1 = 0.
$$
$A$ 限制在 $U$ 上仍是对称算子：对 $x, y \in U$ 有 $(Ax) \cdot y = x \cdot (Ay)$，且 $A(U) \subseteq U$。由归纳假设，$U$ 有标准正交基 $u_2, \ldots, u_n$ 使 $A u_j = \lambda_j u_j$。于是 $u_1, \ldots, u_n$ 是 $\mathbb{R}^n$ 的标准正交特征向量基；令 $Q = (u_1, \ldots, u_n)$，则 $Q^{\top}Q = I$ 且 $Q^{\top} A Q = D$。

(4) 不同特征值的特征向量正交：设 $Au = \lambda u$、$Av = \mu v$，$\lambda \neq \mu$。则
$$
\lambda (u \cdot v) = (Au) \cdot v = u \cdot (Av) = \mu (u \cdot v),
$$
故 $(\lambda - \mu)(u \cdot v) = 0$，即 $u \cdot v = 0$。每个特征子空间取标准正交基，合并即得正交的谱分解表示。$\blacksquare$

## 常见错误

- ✗ 认为实对称矩阵的特征值一定互异。反例：$I_n$ 的特征值全为 $1$，但可正交对角化；实对称只保证可正交对角化，不保证特征值互异。
- ✗ 认为“可对角化”就等于“可正交对角化”。反例：$\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ 有两个互异特征值，可对角化，但特征向量不正交，不能正交对角化。
- ✗ 认为特征值全为实数就可正交对角化。反例：$\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ 特征值为实数但非对称；关键是 $A$ 对称。
- ✗ 对复矩阵照搬结论。反例：复对称矩阵 $\begin{pmatrix} 1 & \mathrm{i} \\ \mathrm{i} & 1 \end{pmatrix}$ 的特征值为 $1 \pm \mathrm{i}$，并不正交对角化；复情形的正确推广是 Hermite 矩阵。

## 推论与应用

- 二次型标准化：正交变换 $x = Qy$ 把 $x^{\top} A x$ 化为 $\sum_i \lambda_i y_i^2$，且保持长度与内积，是二次型理论的几何基础（[[CROSS-007]]）。
- 正定性判据：实对称矩阵正定当且仅当全部特征值为正；正定矩阵可正交对角化，其平方根由对 $D$ 开方得到。
- 谱范数：$\|A\|_2 = \max_i |\lambda_i|$，用于迭代法收敛性分析（[[CROSS-002]]）与数值稳定性估计。
- 奇异值分解：任意实矩阵 $B$ 的 SVD 可由 $B^{\top}B$（实对称）的正交对角化得到。

## 链接

- 前置：[[ALG-THM-040]] 可对角化判据、[[ALG-THM-039]] 特征向量无关、[[ALG-THM-007]] 代数基本定理
- 工具：[[ALG-DEF-035]] 特征值、[[ALG-DEF-036]] 特征多项式、[[ALG-THM-024]] 齐次方程组非零解
- 相关：[[ALG-THM-043]] Jordan 标准形（一般矩阵的对比）、[[CROSS-002]]、[[CROSS-007]]

## 跨专业应用

- **数据科学**：PCA 对协方差矩阵（实对称半正定）作正交对角化，特征向量是主成分方向、特征值是各方向方差；正交性保证主成分互不相关。
- **量子力学**：Hermite 算子的谱定理（实对称矩阵是其有限维版本）保证可观测量有实特征值、本征态可取正交归一基，这是测量公设的数学基础。
- **数值线性代数**：对称特征值问题有稳定高效的算法（Jacobi、Lanczos、分治），特征值条件数好；SVD、最小二乘、谱聚类都基于实对称矩阵的正交对角化。
