---
title: "含参数方程组分类讨论"
type: problem
id: ALG-PROB-011
subject: algebra
chapter: 03-linear-equations
tags:
  - 线性方程组
  - 含参数
  - 分类讨论
depends:
  - ALG-THM-026
  - ALG-THM-027
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.4 习题"
difficulty: 4
tests:
  - ALG-THM-026
  - ALG-THM-027
related:
  - ALG-EX-011
---

## 题目

设 $\lambda$ 为实数，讨论 $\lambda$ 取何值时下面的线性方程组有唯一解、无穷多解或无解；在有解时求出全部解：

$$
\begin{cases}
\lambda x + y + z = 1, \\
x + \lambda y + z = \lambda, \\
x + y + \lambda z = \lambda^2.
\end{cases}
$$

## 提示

<details><summary>点击展开提示</summary>

- 系数矩阵是方阵，先算行列式 $\det A = (\lambda + 2)(\lambda - 1)^2$。$\det A \neq 0$ 时唯一解；两个特殊值 $\lambda = 1$、$\lambda = -2$ 分别代入原方程组讨论。
- 求唯一解时不必硬消元：把三个方程相加可以得到 $(\lambda + 2)(x + y + z) = 1 + \lambda + \lambda^2$，从而先求出 $x + y + z$，再逐个解未知量。
- 判断特殊值的解的情况时，比较 $\operatorname{rank}(A)$ 与 $\operatorname{rank}(A \mid b)$（[[ALG-THM-027]]）。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**解：** 系数矩阵与增广矩阵为
$$
A = \begin{pmatrix}
\lambda & 1 & 1 \\
1 & \lambda & 1 \\
1 & 1 & \lambda
\end{pmatrix},
\quad
(A \mid b) = \left(\begin{array}{ccc|c}
\lambda & 1 & 1 & 1 \\
1 & \lambda & 1 & \lambda \\
1 & 1 & \lambda & \lambda^2
\end{array}\right).
$$
计算 $\det A = (\lambda + 2)(\lambda - 1)^2$。

**情形一：$\lambda \neq 1$ 且 $\lambda \neq -2$。** 此时 $\det A \neq 0$，$A$ 可逆，$\operatorname{rank}(A) = \operatorname{rank}(A \mid b) = 3 = n$，方程组有唯一解。

把三个方程相加：
$$
(\lambda + 2)(x + y + z) = 1 + \lambda + \lambda^2
\quad\Longrightarrow\quad
x + y + z = \frac{\lambda^2 + \lambda + 1}{\lambda + 2}.
$$
记 $s = x + y + z$。由第一个方程 $\lambda x + y + z = 1$ 减去 $s$，得
$$
(\lambda - 1)x = 1 - s
= \frac{1 - \lambda^2}{\lambda + 2}
= \frac{-(\lambda - 1)(\lambda + 1)}{\lambda + 2},
$$
故 $x = -\dfrac{\lambda + 1}{\lambda + 2}$。同理，由第二个方程得
$$
(\lambda - 1)y = \lambda - s = \frac{\lambda - 1}{\lambda + 2},
\quad\text{故 } y = \frac{1}{\lambda + 2}.
$$
由第三个方程得
$$
(\lambda - 1)z = \lambda^2 - s = \frac{(\lambda + 1)^2(\lambda - 1)}{\lambda + 2},
\quad\text{故 } z = \frac{(\lambda + 1)^2}{\lambda + 2}.
$$
唯一解为 $x = -\dfrac{\lambda + 1}{\lambda + 2}$，$y = \dfrac{1}{\lambda + 2}$，$z = \dfrac{(\lambda + 1)^2}{\lambda + 2}$。

**情形二：$\lambda = 1$。** 三个方程都化为 $x + y + z = 1$，故
$$
\operatorname{rank}(A) = 1 = \operatorname{rank}(A \mid b) < 3,
$$
方程组有无穷多解，自由参数个数为 $3 - 1 = 2$。通解为
$$
(x, y, z) = (1 - s - t,\ s,\ t), \quad s, t \in \mathbb{R}.
$$

**情形三：$\lambda = -2$。** 把三个方程相加，左端为
$$
(-2 + 1 + 1)x + (1 - 2 + 1)y + (1 + 1 - 2)z = 0,
$$
右端为 $1 + (-2) + 4 = 3$，得到矛盾 $0 = 3$，故方程组无解。此时
$$
\operatorname{rank}(A \mid b) = \operatorname{rank}(A) + 1 = 3.
$$

综上：$\lambda \neq 1, -2$ 时有唯一解；$\lambda = 1$ 时有无穷多解；$\lambda = -2$ 时无解。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-027]]：用 $\operatorname{rank}(A)$ 与 $\operatorname{rank}(A \mid b)$ 的关系判定相容性与解的唯一性。
- [[ALG-THM-026]]：$\lambda = 1$ 时解集是“特解加齐次解空间”，自由参数个数等于 $n - r$。
- 方阵情形下 $\det A = 0$ 的参数值是分类的边界，重根与单根对应不同的秩行为。
- 对称方程组的求和技巧可以减少消元运算量。
