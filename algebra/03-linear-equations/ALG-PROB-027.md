---
title: "矩阵乘积的秩不等式"
type: problem
id: ALG-PROB-027
subject: algebra
chapter: 03-linear-equations
tags:
  - 矩阵的秩
  - 秩不等式
  - 线性映射
depends:
  - ALG-THM-022
  - ALG-THM-023
  - ALG-THM-025
uses: []
status: stable
source: "丘维声《高等代数》第3版 §3.3–§3.4"
difficulty: 4
related:
  - ALG-THM-021
  - ALG-DEF-034
tests:
  - ALG-THM-022
  - ALG-THM-023
  - ALG-THM-025
---

## 题目

设 $A$ 是 $m\times n$ 矩阵，$B$ 是 $n\times s$ 矩阵。

<!-- markdownlint-disable MD029 -->

1. 证明 $\operatorname{rank}(AB)\le \min\{\operatorname{rank}A,\operatorname{rank}B\}$。
2. 证明 Sylvester 秩不等式

$$
\operatorname{rank}(AB)\ge \operatorname{rank}A+\operatorname{rank}B-n.
$$

3. 举例说明第 2 问中的等号可以成立，也可以不成立。

<!-- markdownlint-enable MD029 -->

## 提示

<details><summary>点击展开提示</summary>

把 $A,B$ 分别看成线性映射 $\mathbb{R}^s\to\mathbb{R}^n\to\mathbb{R}^m$。第 1 问用“像空间包含关系 + 复合不增加维数”；第 2 问对 $B$ 用秩-零化度定理，并比较 $\ker(AB)$ 与 $\ker B$ 的维数；第 3 问取 $n=2$ 的低秩矩阵尝试。

</details>

## 解答

<details><summary>点击展开完整解答</summary>

记 $r(A)=\operatorname{rank}A$，$r(B)=\operatorname{rank}B$。

**第 1 问。**

把 $A,B$ 分别视为线性映射 $A:\mathbb{R}^n\to\mathbb{R}^m$、$B:\mathbb{R}^s\to\mathbb{R}^n$。则
$$
\operatorname{Im}(AB)=A(\operatorname{Im}B)\subseteq \operatorname{Im}A,
$$
所以 $\operatorname{rank}(AB)=\dim\operatorname{Im}(AB)\le \dim\operatorname{Im}A=\operatorname{rank}A$。

另一方面，$\operatorname{Im}(AB)$ 是 $\operatorname{Im}B$ 在 $A$ 下的像，故
$$
\dim\operatorname{Im}(AB)\le \dim\operatorname{Im}B,
$$
即 $\operatorname{rank}(AB)\le \operatorname{rank}B$。两式合并即得。

**第 2 问。**

对线性映射 $B:\mathbb{R}^s\to\mathbb{R}^n$ 用秩-零化度定理（[[ALG-THM-025]] 的线性映射版本）：
$$
\dim\ker B=s-\operatorname{rank}B.
$$
又 $\ker B\subseteq \ker(AB)$，因为 $Bx=0\implies ABx=0$。于是
$$
\dim\ker(AB)\ge \dim\ker B=s-\operatorname{rank}B.
$$
对 $AB:\mathbb{R}^s\to\mathbb{R}^m$ 再用秩-零化度定理：
$$
\operatorname{rank}(AB)=s-\dim\ker(AB)
\le s-(s-\operatorname{rank}B)=\operatorname{rank}B.
$$
这个估计只给出第 1 问的一半，需要更精细地分解。

将 $A$ 限制在子空间 $\operatorname{Im}B$ 上，记 $A|_{\operatorname{Im}B}$。由秩-零化度定理，
$$
\dim\operatorname{Im}B=\operatorname{rank}(A|_{\operatorname{Im}B})+\dim\bigl(\ker A\cap\operatorname{Im}B\bigr).
$$
其中 $\operatorname{rank}(A|_{\operatorname{Im}B})=\operatorname{rank}(AB)$。又 $\ker A\cap\operatorname{Im}B\subseteq\ker A$，故
$$
\dim\bigl(\ker A\cap\operatorname{Im}B\bigr)\le \dim\ker A=n-\operatorname{rank}A.
$$
代入得
$$
\operatorname{rank}B\le \operatorname{rank}(AB)+n-\operatorname{rank}A,
$$
即
$$
\operatorname{rank}(AB)\ge \operatorname{rank}A+\operatorname{rank}B-n.
$$
$\blacksquare$

**第 3 问。**

**等号成立**：取 $A=B=I_2$，$n=2$。则 $\operatorname{rank}(AB)=2$，而
$$
\operatorname{rank}A+\operatorname{rank}B-n=2+2-2=2,
$$
故等号成立。

**等号不成立**：取
$$
A=B=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad n=2.
$$
则 $\operatorname{rank}A=\operatorname{rank}B=\operatorname{rank}(AB)=1$，而
$$
\operatorname{rank}A+\operatorname{rank}B-n=1+1-2=0,
$$
此时左边 $1$ 严格大于右边 $0$。$\blacksquare$

</details>

## 考察点

- 矩阵乘积秩的上界与下界（Sylvester 不等式）；
- 线性映射的像、核与秩-零化度定理的熟练运用；
- 通过限制映射到子空间进行维数分解；
- 用具体低秩矩阵验证不等式取等条件。

## 链接

- 矩阵的秩：[[ALG-DEF-020]]
- 行秩等于列秩：[[ALG-THM-022]]
- 秩的性质：[[ALG-THM-023]]
- 秩-零化度定理：[[ALG-THM-025]]
