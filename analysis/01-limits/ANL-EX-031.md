---
title: "有界数列收敛当且仅当所有收敛子列极限相同"
type: example
id: ANL-EX-031
subject: analysis
chapter: 01-limits
tags:
  - 极限
  - 子列
  - Cauchy 准则
  - 致密性定理
depends:
  - ANL-DEF-002
  - ANL-DEF-004
  - ANL-DEF-005
  - ANL-DEF-006
  - ANL-THM-001
  - ANL-THM-003
  - ANL-THM-007
  - ANL-THM-008
uses: []
status: stable
source: "华东师范大学《数学分析》第5版 §2.3、§7.3 例题"
difficulty: 4
illustrates:
  - ANL-THM-007
  - ANL-THM-008
related:
  - ANL-PROB-005
  - ANL-PROB-007
  - ANL-PROB-008
---

<!-- 正文以 H2 开头。条目标题统一由 frontmatter `title` 字段提供。 -->

## 题目

设 $\{a_n\}$ 是有界数列。证明：$\{a_n\}$ 收敛，当且仅当 $\{a_n\}$ 的所有收敛子列都收敛于同一个实数。

## 分析

必要性的思路是"子列继承极限"加唯一性。充分性才是难点：要证整个数列收敛，直接找极限无从下手，于是走"Cauchy 列"这条迂回路线——[[ANL-THM-007]] 断言收敛与 Cauchy 列等价，把问题化为估计同一数列不同项之间的距离。

反设 $\{a_n\}$ 不是 Cauchy 列，则存在 $\varepsilon_0 > 0$ 和两列趋于无穷的下标 $m_k, n_k$，使 $|a_{m_k} - a_{n_k}| \ge \varepsilon_0$：两列项始终隔开一段距离。由于整个数列有界，从 $\{a_{m_k}\}$ 与 $\{a_{n_k}\}$ 中可连续两次使用致密性定理（[[ANL-THM-008]]）抽出两个收敛子列，其极限之差不小于 $\varepsilon_0$，与题设矛盾。

## 证明 / 解答

**证明：**

**必要性。** 设 $a_n \to L$，$\{a_{n_k}\}$ 是任一收敛子列，$a_{n_k} \to L'$。由子列定义 $n_k \to \infty$，故 $a_{n_k} \to L$。由 [[ANL-THM-001]] 极限唯一，$L' = L$。所以所有收敛子列的极限都相同。

**充分性。** 设 $\{a_n\}$ 的所有收敛子列都收敛于同一个数。

先证 $\{a_n\}$ 是 Cauchy 列。反设不是，由 [[ANL-DEF-002]] 的否定，存在 $\varepsilon_0 > 0$，使对任意 $N$ 都存在 $m, n > N$ 满足 $|a_m - a_n| \ge \varepsilon_0$。据此归纳取出
$$
m_1 < n_1 < m_2 < n_2 < \cdots, \qquad |a_{m_k} - a_{n_k}| \ge \varepsilon_0.
$$

由 $\{a_n\}$ 有界，$\{a_{m_k}\}$ 有界，由 [[ANL-THM-008]] 存在收敛子列 $a_{m_{k_j}} \to \alpha$。同理 $\{a_{n_{k_j}}\}$ 有界，再由 [[ANL-THM-008]] 取子列 $a_{n_{k_{j_l}}} \to \beta$，同时 $a_{m_{k_{j_l}}} \to \alpha$。

在 $|a_{m_{k_{j_l}}} - a_{n_{k_{j_l}}}| \ge \varepsilon_0$ 中令 $l \to \infty$，由 [[ANL-THM-003]] 的比较定理得 $|\alpha - \beta| \ge \varepsilon_0 > 0$，故 $\alpha \ne \beta$。但 $\{a_{m_{k_{j_l}}}\}$ 与 $\{a_{n_{k_{j_l}}}\}$ 都是 $\{a_n\}$ 的收敛子列，按假设应收敛于同一个数，矛盾。所以 $\{a_n\}$ 是 Cauchy 列，由 [[ANL-THM-007]] 知 $\{a_n\}$ 收敛。$\blacksquare$

## 关键技巧

- **把"收敛"换成"Cauchy 列"**：极限值未知时，Cauchy 条件只看项与项的距离，是可行路线。
- **两次使用致密性定理**：先抽 $\{a_{m_k}\}$ 的收敛子列，再在同一组下标框架内抽 $\{a_{n_k}\}$ 的收敛子列，保证两个极限对应同一批项。
- **比较定理只传递非严格不等号**：故只能得到 $|\alpha - \beta| \ge \varepsilon_0$。

## 变式

- **变式 1**：说明"有界"条件不能去掉。提示：$a_n = n$ 没有收敛子列，"所有收敛子列极限相同"空洞地成立，但数列发散。
- **变式 2**：举例说明有界数列的收敛子列可以有两个不同极限。提示：$a_n = (-1)^n$，偶数项趋于 $1$，奇数项趋于 $-1$。

## 链接

- 所用定理：[[ANL-THM-007]] Cauchy 收敛准则、[[ANL-THM-008]] Bolzano–Weierstrass 定理
- 前置定义：[[ANL-DEF-002]] Cauchy 列、[[ANL-DEF-005]] 有界数列、[[ANL-DEF-006]] 子列
- 相关习题：[[ANL-PROB-005]]、[[ANL-PROB-007]]、[[ANL-PROB-008]]
