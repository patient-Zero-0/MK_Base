---
title: "维数公式（子空间的和）"
type: theorem
id: ALG-THM-030
subject: algebra
chapter: 04-linear-spaces
tags:
  - 维数公式
  - 子空间
  - 和
depends:
  - ALG-DEF-029
  - ALG-THM-029
uses: []
status: stable
source: "丘维声《高等代数》第3版 §4.5"
difficulty: 3
related:
  - ALG-THM-031
  - ALG-THM-035
  - ALG-PROB-014
corollaries:
  - ALG-THM-031
  - ALG-THM-035
applications:
  - "编码理论：两个线性码的和码维数由该公式确定"
  - "信号处理：两个频带子空间的重叠维数决定和空间维数"
  - "线性方程组：解空间的交与和的维数关系用于判断解结构"
---

## 条件

设 $V$ 是有限维线性空间，$U, W$ 是 $V$ 的子空间。由 [[ALG-DEF-029]]，$U + W$ 与 $U \cap W$ 也都是子空间。

## 结论

$$
\dim(U + W) = \dim U + \dim W - \dim(U \cap W).
$$

## 几何/直觉理解

这个公式就是集合论容斥原理在线性空间中的版本：把两个子空间的维数直接相加时，重叠部分 $U \cap W$ 的每个维度都被计算了两遍，所以要减去一次。可以用几个几何例子检验：

- 在 $\mathbb{R}^3$ 中取两张不同的过原点平面，各自维数 $2$，交是一条过原点直线（维数 $1$），和是整个空间（维数 $3$），恰好 $3 = 2 + 2 - 1$。
- 取两张相同的平面，交等于它们自身（维数 $2$），和也是这张平面（维数 $2$），即 $2 = 2 + 2 - 2$。
- 取一条过原点直线和一张包含它的平面，交是直线（维数 $1$），和是平面（维数 $2$），即 $2 = 1 + 2 - 1$。

对比集合的容斥，这里不需要任何"概率"或"测度"的概念，全部信息都由向量个数（维数）承载。这也说明"维数"是比"元素个数"更适合线性空间的计数方式：子空间一般有无穷多个向量，但维数是有限整数。

## 证明

**证明：** 设 $\dim(U \cap W) = m$，$\dim U = r$，$\dim W = s$。取 $U \cap W$ 的一组基
$$
\gamma_1, \ldots, \gamma_m.
$$
由基扩充定理（[[ALG-THM-029]]），把它分别扩充为 $U$ 与 $W$ 的基：
$$
\gamma_1, \ldots, \gamma_m, \alpha_1, \ldots, \alpha_{r-m} \quad \text{（} U \text{ 的基）},
$$
$$
\gamma_1, \ldots, \gamma_m, \beta_1, \ldots, \beta_{s-m} \quad \text{（} W \text{ 的基）}.
$$
令 $B$ 为这三部分合并成的向量组，共有 $m + (r - m) + (s - m) = r + s - m$ 个向量。证明 $B$ 是 $U + W$ 的基。

**张成。** $U$ 中每个向量可由 $\gamma$ 与 $\alpha$ 线性组合，$W$ 中每个向量可由 $\gamma$ 与 $\beta$ 线性组合，故任一 $u + w$ 可由 $B$ 线性组合；反向包含显然。因此 $\operatorname{span}(B) = U + W$。

**线性无关。** 设
$$
\sum_i x_i \gamma_i + \sum_j y_j \alpha_j + \sum_k z_k \beta_k = 0.
$$
记 $z = \sum_k z_k \beta_k$。由上式，$z = -\bigl(\sum_i x_i \gamma_i + \sum_j y_j \alpha_j\bigr) \in U$；又 $z \in W$，故 $z \in U \cap W = \operatorname{span}(\gamma_1, \ldots, \gamma_m)$。设 $z = \sum_i c_i \gamma_i$。于是
$$
\sum_k z_k \beta_k - \sum_i c_i \gamma_i = 0.
$$
这是 $W$ 的基 $\{\gamma_1, \ldots, \gamma_m, \beta_1, \ldots, \beta_{s-m}\}$ 的一个线性关系，由基的线性无关性得所有 $z_k = 0$、所有 $c_i = 0$。于是原式化为
$$
\sum_i x_i \gamma_i + \sum_j y_j \alpha_j = 0.
$$
这是 $U$ 的基的一个线性关系，得所有 $x_i = 0$、所有 $y_j = 0$。故 $B$ 线性无关。

于是 $B$ 是 $U + W$ 的基，所以
$$
\dim(U + W) = |B| = r + s - m = \dim U + \dim W - \dim(U \cap W). \quad \blacksquare
$$

## 常见错误

- ✗ 把交集维数写成两个维数之积。反例：$\mathbb{R}^3$ 中两张不同过原点平面，$\dim(U \cap W) = 1$，而 $\dim U \cdot \dim W = 4$；乘积超过全空间维数，显然不可能。
- ✗ 认为 $\dim(U + W) = \dim U + \dim W$ 总成立。反例：$U = W = \operatorname{span}(e_1)$，$\dim(U + W) = 1$ 而 $\dim U + \dim W = 2$；只有 $U \cap W = \{0\}$ 时相加才成立（[[ALG-THM-031]]）。
- ✗ 忘记有限维前提。在无限维空间中维数是基数，基数没有通常的减法，公式两端无法这样相减；本证明依赖"取基、扩充、数有限个向量"，只在有限维成立。
- ✗ 把公式错误地套给多个子空间。对三个子空间，直接写成"维数之和减去两两交的维数"一般不对，因为三重交会被反复加减；多子空间情形应逐个合并，或用直和判定（[[ALG-THM-031]]）。

## 推论与应用

- $U + W$ 是直和当且仅当 $\dim(U + W) = \dim U + \dim W$，这给出直和的一个可计算的判据（[[ALG-THM-031]]）。
- 不等式链：$\dim(U + W) \le \dim U + \dim W$，以及 $\dim(U \cap W) \ge \dim U + \dim W - \dim V$；后者在证明两个子空间必有非零交时非常有用。
- 若 $V = W \oplus U$，则 $\dim U = \dim V - \dim W$，即补空间的维数唯一（[[ALG-THM-035]]）。
- 典型应用见 [[ALG-PROB-014]] 维数公式应用。

## 链接

- 前置：[[ALG-DEF-029]] 子空间的和与直和、[[ALG-THM-029]] 基扩充定理
- 后续：[[ALG-THM-031]] 直和的等价判定、[[ALG-THM-035]] 补空间的存在性
- 典型练习：[[ALG-PROB-014]] 维数公式应用

## 跨专业应用

- **编码理论**：两个线性码之和 $C_1 + C_2$ 仍是线性码，其维数由 $\dim C_1 + \dim C_2 - \dim(C_1 \cap C_2)$ 给出，是构造好码时估计码率的依据。
- **信号处理**：两个频带受限信号子空间的重叠维数决定合成空间的维数，可用于分析滤波器组与子带分解中的自由度。
- **线性方程组**：齐次解空间与列空间的维数关系由此公式与秩-零化度定理连接，用于判断解集的自由度。
