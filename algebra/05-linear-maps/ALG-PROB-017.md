---
title: "核、像与秩-零化度综合"
type: problem
id: ALG-PROB-017
subject: algebra
chapter: 05-linear-maps
tags:
  - 核
  - 像
  - 秩-零化度
  - 直和
depends:
  - ALG-DEF-029
  - ALG-DEF-032
  - ALG-DEF-034
  - ALG-THM-031
  - ALG-THM-037
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.1 习题"
difficulty: 3
tests:
  - ALG-THM-037
  - ALG-DEF-034
  - ALG-THM-031
related:
  - ALG-EX-015
  - ALG-PROB-018
---

## 题目

设 $V$ 是 $n$ 维线性空间，$\varphi: V \to V$ 是线性变换，记 $\varphi^k$ 为 $\varphi$ 的 $k$ 次复合。

1. 证明 $\ker \varphi \subseteq \ker \varphi^2 \subseteq \cdots$ 且 $\operatorname{im} \varphi \supseteq \operatorname{im} \varphi^2 \supseteq \cdots$；
2. 证明：若存在 $k$ 使 $\ker \varphi^k = \ker \varphi^{k+1}$，则对一切 $m \geq k$ 有 $\ker \varphi^m = \ker \varphi^k$；
3. 证明 $\operatorname{im} \varphi = \operatorname{im} \varphi^2$ 当且仅当 $\ker \varphi = \ker \varphi^2$；
4. 若 $\operatorname{im} \varphi = \operatorname{im} \varphi^2$，证明 $V = \ker \varphi \oplus \operatorname{im} \varphi$；
5. 举例说明 $\operatorname{im} \varphi = \operatorname{im} \varphi^2$ 不能推出 $\varphi$ 可逆。

## 提示

<details><summary>点击展开提示</summary>

- 第 1、2 问只用复合的定义与归纳法，不需要额外工具。
- 第 3 问把像与核的维数用秩-零化度定理（[[ALG-THM-037]]）联系起来：像相等等价于秩相等，也等价于零化度相等。
- 第 4 问先证 $V = \ker \varphi + \operatorname{im} \varphi$：任取 $v$，把 $\varphi(v)$ 写成 $\varphi^2(w)$，再拆出核中元素；然后用第 3 问说明交为零。
- 第 5 问在 $\mathbb{R}^2$ 上考虑投影 $\varphi(x,y) = (x,0)$。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

**第 1 问。** 若 $v \in \ker \varphi^k$，则 $\varphi^k(v) = 0$，于是 $\varphi^{k+1}(v) = \varphi(\varphi^k(v)) = 0$，故 $v \in \ker \varphi^{k+1}$，核递增。又
$$
\operatorname{im} \varphi^{k+1} = \varphi^k(\varphi(V)) \subseteq \varphi^k(V) = \operatorname{im} \varphi^k,
$$
故像递减。

**第 2 问。** 设 $\ker \varphi^k = \ker \varphi^{k+1}$，对 $j$ 归纳证明 $\ker \varphi^{k+j} = \ker \varphi^k$。$j = 0$ 时结论就是假设本身。设 $\ker \varphi^{k+j} = \ker \varphi^k$，取 $v \in \ker \varphi^{k+j+1}$，则 $\varphi^{k+j}(\varphi(v)) = 0$，即 $\varphi(v) \in \ker \varphi^{k+j} = \ker \varphi^k$，于是 $\varphi^{k+1}(v) = \varphi^k(\varphi(v)) = 0$，即 $v \in \ker \varphi^{k+1} = \ker \varphi^k$。反向包含由第 1 问给出，故等式成立。

**第 3 问。** 由秩-零化度定理，$\dim \ker \varphi = n - \operatorname{rank} \varphi$，$\dim \ker \varphi^2 = n - \operatorname{rank} \varphi^2$。因此
$$
\operatorname{im} \varphi = \operatorname{im} \varphi^2 \iff \operatorname{rank} \varphi = \operatorname{rank} \varphi^2 \iff \dim \ker \varphi = \dim \ker \varphi^2.
$$
由第 1 问 $\ker \varphi \subseteq \ker \varphi^2$，有限维空间的两个子空间维数相等即相等；反之亦然。

**第 4 问。** 任取 $v \in V$，由 $\operatorname{im} \varphi = \operatorname{im} \varphi^2$ 及 $\varphi(v) \in \operatorname{im} \varphi$，存在 $w$ 使 $\varphi(v) = \varphi^2(w)$，于是 $v - \varphi(w) \in \ker \varphi$，且 $\varphi(w) \in \operatorname{im} \varphi$。故 $V = \ker \varphi + \operatorname{im} \varphi$。

再证交为零：若 $u \in \ker \varphi \cap \operatorname{im} \varphi$，则 $u = \varphi(w)$ 且 $\varphi(u) = 0$，故 $w \in \ker \varphi^2 = \ker \varphi$（第 3 问），从而 $u = \varphi(w) = 0$。所以 $V = \ker \varphi \oplus \operatorname{im} \varphi$（[[ALG-THM-031]]）。

**第 5 问。** 取 $V = \mathbb{R}^2$，$\varphi(x,y) = (x,0)$。则 $\varphi^2 = \varphi$，故 $\operatorname{im} \varphi = \operatorname{im} \varphi^2$；但 $\ker \varphi = \{(0,y) \mid y \in \mathbb{R}\} \neq \{0\}$，所以 $\varphi$ 不可逆。$\blacksquare$

</details>

## 考察点

- [[ALG-THM-037]] 秩-零化度定理：连接核与像的维数
- [[ALG-DEF-034]] 核与像的定义与基本性质
- [[ALG-THM-031]] 直和的等价判定
- 归纳法证明子空间链稳定
- 反例构造与"秩相等推不出可逆"的辨析

## 链接

- 前置：[[ALG-DEF-032]] 线性变换、[[ALG-DEF-034]] 核与像
- 核心定理：[[ALG-THM-037]] 秩-零化度定理、[[ALG-THM-031]] 直和判定
- 相关例题：[[ALG-EX-015]] 求线性变换的矩阵、核与像
- 相关习题：[[ALG-PROB-018]] 对角化判定与计算
