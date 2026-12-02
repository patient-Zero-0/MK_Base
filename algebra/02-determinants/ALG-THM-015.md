---
title: "行列式乘法定理"
type: theorem
id: ALG-THM-015
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 乘法
  - 分块矩阵
depends:
  - ALG-DEF-010
  - ALG-THM-010
  - ALG-THM-012
  - ALG-THM-014
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.4"
difficulty: 3
related:
  - ALG-THM-017
  - ALG-THM-038
corollaries:
  - ALG-THM-017
applications:
  - "数值分析：LU 分解的行列式等于各主元乘积，乘法定理保证消元过程保持行列式的乘积结构"
  - "密码学：Hill 密码复合加密的行列式等于各密钥矩阵行列式之积，可用于检验复合密钥的可逆性"
  - "概率统计：多元随机变量线性变换的密度换元公式中出现 Jacobi 行列式的绝对值，复合变换对应行列式相乘"
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 条件

设 $A, B$ 是数域 $K$ 上的 $n$ 阶方阵。

## 结论

$$
\det(AB) = \det A \cdot \det B.
$$
由此立即得到：$\det(AB) = \det(BA)$（即使 $AB \neq BA$）；$\det(A_1 \cdots A_m) = \det A_1 \cdots \det A_m$；$\det(A^k) = (\det A)^k$；$A$ 可逆时 $\det(A^{-1}) = 1/\det A$；$P$ 可逆时 $\det(P^{-1}AP) = \det A$（相似不变量，见 [[ALG-THM-038]]）。

## 几何/直觉理解

行列式是线性变换的**体积缩放因子**。$B$ 把单位立方体变为体积 $|\det B|$ 的平行六面体，再用 $A$ 变换一次，体积又乘 $|\det A|$；复合变换 $AB$ 先作用 $B$ 再作用 $A$，总缩放因子自然是两因子之积。这与一元微积分中"复合函数的导数相乘"完全平行：链式法则说局部伸缩率相乘，这里说整体伸缩率相乘。

反过来的读法是：**行列式把矩阵乘法变成数的乘法**。几何直觉只保证绝对值关系，符号部分来自定向复合，而两个定向符号相乘也恰为 $\det A \det B$，故等式对符号同样成立。

## 证明

**证明：** 构造 $2n$ 阶分块矩阵
$$
M = \begin{pmatrix} A & 0 \\ -I_n & B \end{pmatrix}.
$$

**第一步：用 Laplace 定理计算 $\det M$。** 由 [[ALG-THM-014]]，取前 $n$ 行按 $k = n$ 展开。前 $n$ 行右半块为零，故任何包含第 $n+1, \ldots, 2n$ 列的列组对应子式都含零列；唯一可能非零的列组是 $J = \{1, \ldots, n\}$，子式为 $\det A$，互补子式为 $\det B$，符号为 $(-1)^{n(n+1)} = 1$。故
$$
\det M = \det A \cdot \det B.
$$

**第二步：用初等列变换化简。** 对 $j = 1, \ldots, n$，把第 $j$ 列的适当倍数加到第 $n+j$ 列：
$$
C_{n+j} \leftarrow C_{n+j} + \sum_{k=1}^{n} b_{kj} C_k.
$$
每一步都是倍加列变换，由 [[ALG-THM-012]] 行列式不变。原来 $C_{n+j} = \begin{pmatrix} 0 \\ B_{\ast j} \end{pmatrix}$，而
$$
\sum_{k=1}^{n} b_{kj} C_k = \sum_{k=1}^{n} b_{kj} \begin{pmatrix} A_{\ast k} \\ -e_k \end{pmatrix} = \begin{pmatrix} A B_{\ast j} \\ -B_{\ast j} \end{pmatrix},
$$
相加得 $\begin{pmatrix} A B_{\ast j} \\ 0 \end{pmatrix}$。于是变换后
$$
N = \begin{pmatrix} A & AB \\ -I_n & 0 \end{pmatrix},
\qquad \det N = \det M.
$$

**第三步：计算 $\det N$。** 同样取前 $n$ 行按 $k = n$ 展开。后 $n$ 行中前 $n$ 列为 $-I_n$、后 $n$ 列为零，故列组 $J$ 若混有第 $n+1, \ldots, 2n$ 中的列，则互补子式含零列而为零。唯一可能非零的列组是 $J = \{n+1, \ldots, 2n\}$：子式为 $\det(AB)$，互补子式为 $\det(-I_n) = (-1)^n$，符号为 $(-1)^{n(2n+1)} = (-1)^n$。故
$$
\det N = (-1)^n \cdot \det(AB) \cdot (-1)^n = \det(AB).
$$

**第四步：合并。** $\det(AB) = \det N = \det M = \det A \det B$。$\blacksquare$

## 常见错误

- ✗ 误以为 $\det(A + B) = \det A + \det B$。反例：$A = B = I_2$ 时 $\det(2I_2) = 4 \neq 2$。
- ✗ 把分块行列式误当成"对角块乘积相减"：误以为 $\det\begin{pmatrix} A & B \\ C & D \end{pmatrix} = \det A \det D - \det B \det C$。反例：$A = B = C = I_2$、$D = 0$ 时实际行列式为 $1$，而"公式"给出 $-1$。
- ✗ 把 $\det(kA)$ 写成 $k\det A$。由多线性 $\det(kA) = k^n \det A$，乘法定理处理的是两个矩阵之积，不是数乘。

## 推论与应用

- **可逆性的乘积判据**：$AB$ 可逆 $\iff$ $\det A \neq 0$ 且 $\det B \neq 0$ $\iff$ $A, B$ 都可逆（[[ALG-THM-017]]）。
- **逆矩阵与伴随矩阵的行列式**：$\det(A^{-1}) = (\det A)^{-1}$；结合 $A^* = (\det A)A^{-1}$ 得 $\det(A^*) = (\det A)^{n-1}$（[[ALG-PROB-006]]）。
- **相似不变量**：相似矩阵的行列式相等，是 [[ALG-THM-038]] 的一部分。
- **在例题与习题中应用**：[[ALG-EX-031]] 用行列式判定可逆并求逆，[[ALG-PROB-022]] 的抽象计算部分。

## 链接

- 前置：[[ALG-DEF-010]]、[[ALG-THM-010]]、[[ALG-THM-012]]
- 证明工具：[[ALG-THM-014]] Laplace 定理
- 直接推论：[[ALG-THM-017]]
- 关联：[[ALG-THM-038]]

## 跨专业应用

- **数值分析**：LU 分解把 $A = LU$ 拆成单位下三角与上三角之积，由乘法定理 $\det A = \det L \det U = \prod_i u_{ii}$，这是数值软件计算行列式的依据
- **密码学**：Hill 密码的复合加密对应密钥矩阵相乘，总密钥的行列式等于各密钥行列式之积，可在不解密的情况下检验复合密钥是否可逆
- **概率统计**：多元随机变量经线性变换后密度函数出现 Jacobi 行列式的绝对值；若再作一次线性变换，复合变换的 Jacobi 行列式等于两次行列式之积，与逐次换元一致
