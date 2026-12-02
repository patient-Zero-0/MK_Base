---
title: "行列式基本性质（多线性、反对称、行列对称）"
type: theorem
id: ALG-THM-010
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 基本性质
  - 多线性
  - 反对称
depends:
  - ALG-DEF-009
  - ALG-DEF-010
  - ALG-DEF-013
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.1–§2.2"
difficulty: 3
related:
  - ALG-DEF-009
  - ALG-DEF-013
corollaries:
  - ALG-THM-012
applications:
  - "数值分析：高斯消元或 LU 分解把行列式化为三角阵对角元之积，是计算行列式的标准算法"
  - "经典力学：Hamilton 系统的相空间演化保持体积，其 Jacobi 行列式恒等于 1（Liouville 定理）"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 条件

设 $A = (a_{ij})$ 是数域 $K$ 上的 $n$ 阶方阵，$\det A$ 按 [[ALG-DEF-010]] 的完全展开式定义，$A$ 的行向量记为 $\alpha_1, \ldots, \alpha_n$。

## 结论

| 性质 | 内容 |
|---|---|
| 转置不变 | $\det(A^\top) = \det A$ |
| 行多线性 | 对每行分别线性：$\det(\ldots, u+v, \ldots) = \det(\ldots, u, \ldots) + \det(\ldots, v, \ldots)$，且 $\det(\ldots, ku, \ldots) = k\det(\ldots, u, \ldots)$ |
| 行反对称 | 交换任意两行，行列式变号 |
| 两行相同 | 若 $\alpha_i = \alpha_j$（$i \neq j$），则 $\det A = 0$ |
| 倍加不变 | 把某一行的 $k$ 倍加到另一行，行列式不变 |
| 零行 | 若某行全为零，则 $\det A = 0$ |
| 三角行列式 | 上（下）三角矩阵的行列式等于对角元之积 $a_{11}a_{22}\cdots a_{nn}$ |

由多线性还直接得到两条常用公式：
$$
\det(kA) = k^n \det A, \quad \det(-A) = (-1)^n \det A.
$$

## 几何/直觉理解

把行列式理解为 $n$ 个行向量张成的**有向体积**：多线性对应体积对一条边线性；反对称对应镜像使定向反转；两行相同对应两条边重合、体积被压扁为零；倍加不变对应剪切变换推斜图形而不改体积（Cavalieri 原理）；三角行列式对应把斜六面体扶正为长方体、体积等于各棱之积；转置不变说明行与列地位对称。由此得计算策略：用倍加变换化上三角，读对角元乘积，只记录行交换的符号。

## 证明

**性质 1（转置不变）。** 由 [[ALG-DEF-013]]，令 $\sigma = \pi^{-1}$ 即得 $\det(A^\top) = \det A$；这里用到 [[ALG-DEF-009]] 性质 4：$\operatorname{sgn}(\pi^{-1}) = \operatorname{sgn}(\pi)$。

**性质 2（行多线性）。** 完全展开式中每项恰含第 $i$ 行的一个元素：$u+v$ 时按分配律拆成两个乘积之和，$ku$ 时把公因子 $k$ 提出。

**性质 3（行反对称）。** 设 $B$ 由 $A$ 交换第 $p,q$ 行得到，令 $\tau = (p\ q)$，则 $B_{i,\pi(i)} = A_{\tau(i),\pi(i)}$，故
$$
\det B = \sum_{\pi} \operatorname{sgn}(\pi) \prod_{i=1}^{n} A_{\tau(i),\pi(i)} = \sum_{\pi} \operatorname{sgn}(\pi) \prod_{k=1}^{n} A_{k,\pi(\tau(k))}.
$$
令 $\rho = \pi \circ \tau$，由 [[ALG-DEF-009]] 性质 4，$\operatorname{sgn}(\pi) = \operatorname{sgn}(\rho)\operatorname{sgn}(\tau) = -\operatorname{sgn}(\rho)$，对 $\rho$ 求和得 $\det B = -\det A$。

**性质 4（两行相同）。** 交换这两行矩阵不变，由性质 3 得 $\det A = -\det A$，即 $2\det A = 0$，故 $\det A = 0$。

**性质 5（倍加不变）。** 设 $B$ 的第 $i$ 行为 $\alpha_i + k\alpha_j$，由性质 2，$\det B = \det A + k\det C$，其中 $C$ 是把 $A$ 的第 $i$ 行换成 $\alpha_j$ 的矩阵。$C$ 的第 $i,j$ 行相同，由性质 4，$\det C = 0$，故 $\det B = \det A$。

**性质 6（零行）。** 零行是某行的 $0$ 倍，由性质 2 的齐次性得 $\det A = 0 \cdot \det A = 0$。

**性质 7（三角行列式）。** 设 $A$ 为上三角。项 $\prod_k a_{k,\pi(k)}$ 非零要求 $\pi(k) \geq k$ 对一切 $k$ 成立；把这 $n$ 个不等式相加得 $\sum_k \pi(k) \geq \sum_k k$。但 $\pi$ 是排列，两边都等于 $1 + \cdots + n$，故所有不等式取等号，$\pi(k) = k$。于是只有恒等排列的项非零，$\det A = a_{11}\cdots a_{nn}$。下三角情形由性质 1 化归。$\blacksquare$

## 常见错误

- ✗ 误以为 $\det(A+B) = \det A + \det B$。反例：$A = B = I_2$ 时 $\det(2I_2) = 4 \neq 2$。
- ✗ 误以为 $\det(kA) = k\det A$。反例：$n = 2$、$k = 2$、$A = I_2$ 时 $\det(2A) = 4$，而 $2\det A = 2$。
- ✗ 误以为"某行的 $k$ 倍加到另一行"会改变行列式。反例：$\det\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} = -2$，第二行减去第一行的 $3$ 倍后行列式仍为 $-2$。

## 推论与应用

- **三角化算法**：由性质 5、3、2 把矩阵化为上三角，行列式等于对角元乘积乘以符号因子（[[ALG-THM-012]]）。
- **奇异判据**：若某一行是其余行的线性组合，则行列式为 $0$；反之行列式非零时各行线性无关（[[ALG-THM-017]]）。
- **在例题中应用**：[[ALG-EX-004]] 用性质化简后降阶，[[ALG-EX-030]] 用初等变换化三角计算。

## 链接

- 前置：[[ALG-DEF-010]]、[[ALG-DEF-013]]、[[ALG-DEF-009]]
- 直接推论：[[ALG-THM-012]] 初等变换对行列式的影响

## 跨专业应用

- **数值分析**：高斯消元把 $A$ 化为上三角阵 $U$，则 $\det A = (-1)^s \prod_i u_{ii}$，其中 $s$ 为行交换次数；这是行列式的标准数值算法，复杂度 $O(n^3)$
- **经典力学**：Hamilton 系统的相空间演化保持体积，其 Jacobi 行列式恒等于 $1$，这是统计力学中 Liouville 定理的行列式表述
