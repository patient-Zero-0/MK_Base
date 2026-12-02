---
title: "行列式的加边法（升阶法）"
type: theorem
id: ALG-THM-018
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 计算技巧
  - 加边法
  - 矩阵行列式引理
depends:
  - ALG-DEF-010
  - ALG-DEF-015
  - ALG-THM-010
  - ALG-THM-011
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2"
difficulty: 3
related:
  - ALG-EX-023
  - ALG-EX-030
  - ALG-PROB-005
corollaries: []
applications:
  - "数值分析：秩一更新的行列式可用矩阵行列式引理快速计算，是拟 Newton 方法与递推最小二乘的核心"
  - "机器学习：高斯过程回归的边缘似然含核矩阵加单位阵的行列式，用矩阵行列式引理可把高阶行列式降为低秩更新计算"
  - "信号处理：Kalman 滤波的增益更新与协方差更新用到矩阵求逆引理，其行列式版本即本条的加边恒等式"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 条件

设 $A = (a_{ij})$ 是数域 $K$ 上的 $n$ 阶方阵，$u, v \in K^n$ 是列向量，$A^*$ 是 $A$ 的伴随矩阵（[[ALG-DEF-015]]）。

## 结论

**加边恒等式**：秩一更新 $A + u v^\top$ 的行列式满足
$$
\det(A + u v^\top) = \det A + v^\top A^* u,
$$
且
$$
\det\begin{pmatrix} 1 & v^\top \\ -u & A \end{pmatrix} = \det(A + u v^\top),
$$
左端是 $n+1$ 阶分块行列式。若 $A$ 可逆，则
$$
\det(A + u v^\top) = \det A \cdot (1 + v^\top A^{-1} u).
$$

**常用特例**：若 $D = \operatorname{diag}(d_1, \ldots, d_n)$ 且 $d_i \neq 0$，则
$$
\det(D + u v^\top) = d_1 \cdots d_n \left(1 + \sum_{i=1}^{n} \frac{u_i v_i}{d_i}\right).
$$

**加边法的计算流程**：把复杂行列式写成上述 $n+1$ 阶分块形式，先用新增的"边"化为三角阵，再读对角元乘积；或识别复杂行列式为简单矩阵的秩一更新，化为"对角行列式 + 伴随项"。

## 几何/直觉理解

秩一更新 $A \mapsto A + u v^\top$ 的几何意义是沿方向 $u$ 对空间做一次与 $v$ 有关的"推挤"。若 $A$ 可逆，这一推挤只改变一个方向的体积，新体积等于原体积乘以标量 $1 + v^\top A^{-1}u$。这也解释了 $A$ 奇异时公式依然成立：$\det A$ 项消失，剩下的 $v^\top A^* u$ 衡量"推挤后新长出的那一维体积"。

"加边"把推挤过程显式化为更大的矩阵：第一行记录推挤方向 $v$，第一列（带负号）记录被推挤方向 $u$。消去这些边时恰好还原 $n$ 阶的秩一更新，所以加边前后行列式相等。计算上，它适用于"对角部分简单、非对角部分秩低"的情形，如对角阵加全 $1$ 阵、循环矩阵、箭形矩阵。

## 证明

**第一部分（秩一更新）。** 记 $A$ 的列为 $\alpha_1, \ldots, \alpha_n$，则 $A + uv^\top$ 的第 $j$ 列为 $\alpha_j + v_j u$。由列多线性（[[ALG-THM-010]] 性质 2），按列展开成 $2^n$ 项：不含 $u$ 的只有一项 $\det A$；含两个以上 $u$ 的项有两列成比例，行列式为零；恰含一个 $u$（第 $j$ 列）的项为 $v_j\det(\alpha_1,\ldots,\alpha_{j-1},u,\alpha_{j+1},\ldots,\alpha_n)$，按第 $j$ 列展开得
$$
v_j \sum_{i=1}^{n} u_i (-1)^{i+j} M_{ij} = v_j \sum_{i=1}^{n} u_i A_{ij} = v_j (A^* u)_j.
$$
故 $\det(A + uv^\top) = \det A + \sum_{j} v_j (A^* u)_j = \det A + v^\top A^* u$。

**第二部分（加边恒等式）。** 记 $B = \begin{pmatrix} 1 & v^\top \\ -u & A \end{pmatrix}$，按第一行展开得 $\det B = \det A + \sum_{j} (-1)^{j} v_j \det B_{1,j+1}$，其中 $B_{1,j+1}$ 的第一列为 $-u$、其余列为 $A$ 去掉第 $j$ 列。按第一列展开 $B_{1,j+1}$ 得 $\det B_{1,j+1} = -\sum_{i} u_i (-1)^{i+1}M_{ij}$。代回整理符号得 $\det B = \det A + \sum_{i,j} u_i (-1)^{i+j} M_{ij} v_j = \det A + v^\top A^* u$，由第一部分即得 $\det B = \det(A + uv^\top)$。

**第三部分（可逆简化与对角特例）。** 若 $A$ 可逆，由 [[ALG-THM-017]] 得 $A^* = (\det A)A^{-1}$，代入第一部分即得 $\det A(1 + v^\top A^{-1}u)$。取 $A = D$ 对角、$D^{-1} = \operatorname{diag}(d_i^{-1})$ 代入即得对角特例公式。$\blacksquare$

## 常见错误

- ✗ 认为"加一条边行列式不变"，即误以为恒有 $\det\begin{pmatrix} 1 & v^\top \\ -u & A \end{pmatrix} = \det A$。反例：$n = 1$、$A = (2)$、$u = 1$、$v = 3$ 时左端为 $5$，而 $\det A = 2$；正确结果是 $\det(A + uv^\top) = 5$。
- ✗ 把 $v^\top A^* u$ 写成 $u^\top A^* v$，或把 $A + uv^\top$ 与 $A + vu^\top$ 混用。反例：$A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$、$u = (1,0)^\top$、$v = (0,1)^\top$ 时 $v^\top A^* u = 0$，而 $u^\top A^* v = -2$。
- ✗ 在 $A$ 奇异时拒绝使用公式。加边恒等式对任意方阵成立，可逆假设只用于简化形式。

## 推论与应用

- **矩阵行列式引理**：$\det(A + uv^\top) = \det A(1 + v^\top A^{-1}u)$（$A$ 可逆），由此 $A + uv^\top$ 可逆当且仅当 $1 + v^\top A^{-1}u \neq 0$，此时可用 Sherman–Morrison 公式求逆。
- **箭形行列式**：对角阵加秩一矩阵的行列式公式，是"爪型行列式"计算的通法，见 [[ALG-EX-030]]。
- **低秩推广**：结合分块矩阵初等变换与 Schur 补，可把加边恒等式推广到 $A + UV^\top$ 的情形，见 [[ALG-EX-023]]。

## 链接

- 前置：[[ALG-DEF-010]]、[[ALG-DEF-015]]、[[ALG-THM-010]]、[[ALG-THM-011]]
- 例题：[[ALG-EX-030]]、[[ALG-EX-023]]

## 跨专业应用

- **数值分析**：矩阵行列式引理用于秩一更新算法（拟 Newton、递推最小二乘）高效更新行列式与逆矩阵
- **机器学习**：高斯过程边缘似然含核矩阵加单位阵的行列式，用加边恒等式可把新样本的计算降为低秩更新
