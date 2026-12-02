---
title: "行列式计算综合"
type: problem
id: ALG-PROB-022
subject: algebra
chapter: 02-determinants
tags:
  - 行列式
  - 加边法
  - 初等变换
  - 秩一更新
depends:
  - ALG-THM-010
  - ALG-THM-012
  - ALG-THM-018
uses: []
status: stable
source: "丘维声《高等代数》第3版 §2.2 习题"
difficulty: 3
tests:
  - ALG-THM-010
  - ALG-THM-012
  - ALG-THM-018
related:
  - ALG-EX-030
  - ALG-EX-004
---

## 题目

（1）计算四阶行列式
$$
D = \det\begin{pmatrix}
3 & 1 & 1 & 1 \\
1 & 3 & 1 & 1 \\
1 & 1 & 3 & 1 \\
1 & 1 & 1 & 3
\end{pmatrix}.
$$

（2）设 $u, v \in K^n$ 是列向量。（i）用加边恒等式证明 $\det(I_n + uv^{\top}) = 1 + v^{\top}u$；（ii）证明 $I_n + uv^{\top}$ 可逆当且仅当 $v^{\top}u \neq -1$，并在此时求出它的逆矩阵。

## 提示

<details><summary>点击展开提示</summary>

- 第 1 问：各行元素之和都等于 $6$，把第 2、3、4 列加到第 1 列（[[ALG-THM-012]]），提出公因子后再用第 1 行消去第 1 列其余元素。
- 第 2 问 (i)：在加边恒等式（[[ALG-THM-018]]）中取 $A = I_n$，注意 $I_n^* = I_n$。
- 第 2 问 (ii)：由 [[ALG-THM-017]]，可逆等价于行列式非零；可猜测并直接验证 $(I_n + uv^{\top})^{-1} = I_n - \dfrac{uv^{\top}}{1 + v^{\top}u}$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：**

**第 1 问。** 各行元素之和均为 $6$。把第 2、3、4 列加到第 1 列，由 [[ALG-THM-012]] 倍加列变换不改变行列式；再由 [[ALG-THM-010]] 的行多线性提出公因子 $6$：
$$
D = 6\det\begin{pmatrix}
1 & 1 & 1 & 1 \\
1 & 3 & 1 & 1 \\
1 & 1 & 3 & 1 \\
1 & 1 & 1 & 3
\end{pmatrix}.
$$
把第 1 行的 $-1$ 倍加到第 2、3、4 行（[[ALG-THM-012]]），得
$$
D = 6\det\begin{pmatrix}
1 & 1 & 1 & 1 \\
0 & 2 & 0 & 0 \\
0 & 0 & 2 & 0 \\
0 & 0 & 0 & 2
\end{pmatrix} = 6 \cdot 1 \cdot 2 \cdot 2 \cdot 2 = 48.
$$

**第 2 问 (i)。** 在加边恒等式 $\det(A + uv^{\top}) = \det A + v^{\top}A^*u$（[[ALG-THM-018]]）中取 $A = I_n$。单位矩阵的伴随矩阵 $I_n^* = I_n$，故
$$
\det(I_n + uv^{\top}) = \det I_n + v^{\top}I_n^*u = 1 + v^{\top}u.
$$

**第 2 问 (ii)。** 由 [[ALG-THM-017]]，$I_n + uv^{\top}$ 可逆当且仅当 $\det(I_n + uv^{\top}) \neq 0$，由第 2 问 (i) 即 $v^{\top}u \neq -1$。

当 $v^{\top}u \neq -1$ 时，令 $c = \dfrac{1}{1 + v^{\top}u}$、$B = I_n - c\,uv^{\top}$，用 $v^{\top}u$ 是数的事实展开：
$$
(I_n + uv^{\top})B = I_n + uv^{\top} - c\,uv^{\top} - c\,u(v^{\top}u)v^{\top}
= I_n + \bigl(1 - c - c\,v^{\top}u\bigr)uv^{\top}.
$$
由 $c(1 + v^{\top}u) = 1$ 得 $1 - c - c\,v^{\top}u = 0$，故 $(I_n + uv^{\top})B = I_n$。同理 $B(I_n + uv^{\top}) = I_n$，因此
$$
(I_n + uv^{\top})^{-1} = I_n - \frac{uv^{\top}}{1 + v^{\top}u}.
$$
$\blacksquare$

</details>

## 考察点

- [[ALG-THM-010]]：行列式的基本性质与数乘性质
- [[ALG-THM-012]]：倍加列变换与倍加行变换不改变行列式
- [[ALG-THM-018]]：加边恒等式与秩一更新的行列式
- [[ALG-THM-017]]：行列式判据与秩一更新矩阵的求逆

## 链接

- 前置：[[ALG-THM-010]]、[[ALG-THM-012]]、[[ALG-THM-018]]
- 例题：[[ALG-EX-030]] 初等变换与加边法计算行列式
- 相关：[[ALG-EX-004]] 用性质与降阶展开计算具体行列式
