---
title: "核与像（值域）"
type: definition
id: ALG-DEF-034
subject: algebra
chapter: 05-linear-maps
tags:
  - 核
  - 像
  - 零空间
  - 值域
depends:
  - ALG-DEF-032
  - ALG-DEF-024
  - ALG-DEF-025
uses: []
status: stable
source: "丘维声《高等代数》第3版 §5.1"
difficulty: 2
related:
  - ALG-THM-037
  - ALG-DEF-035
  - ALG-EX-015
applications:
  - "信号处理：线性滤波器的核就是被完全滤除的信号子空间，像则是滤波器能输出的全部波形"
  - "微分方程：齐次线性方程的解空间是微分算子的核，通解等于特解加核中元素"
  - "编码理论：线性码是校验矩阵的核，纠错能力与核的维数直接相关"
---

## 定义陈述

设 $\varphi: V \to W$ 是域 $F$ 上线性空间之间的线性映射（[[ALG-DEF-032]]）。

$\varphi$ 的**核**（kernel），也称**零空间**，定义为
$$
\ker \varphi = \{v \in V \mid \varphi(v) = 0\} \subseteq V.
$$
$\varphi$ 的**像**（image），也称**值域**，定义为
$$
\operatorname{im} \varphi = \{\varphi(v) \mid v \in V\} \subseteq W.
$$

由 $\varphi(0) = 0$ 知 $0 \in \ker \varphi$，且 $\ker \varphi$ 是 $V$ 的子空间、$\operatorname{im} \varphi$ 是 $W$ 的子空间（[[ALG-DEF-024]]）：核对加法与数乘封闭是因为 $\varphi$ 保持运算，像对运算封闭是因为像中的向量都能写成 $\varphi(v)$，而 $\varphi(v) + \varphi(u) = \varphi(v + u)$ 仍在像中。

常用判据：$\varphi$ 是单射当且仅当 $\ker \varphi = \{0\}$；$\varphi$ 是满射当且仅当 $\operatorname{im} \varphi = W$。这两个判据把“映射的整体性质”化归为“两个子空间的大小”。

## 与相近概念的区别

| 概念 | 关键差别 |
|---|---|
| 核 $\ker \varphi$ | 定义在定义域 $V$ 中，收集被压为零的向量 |
| 像 $\operatorname{im} \varphi$ | 定义在陪域 $W$ 中，收集变换能到达的向量 |
| 零空间 $N(A)$ | 矩阵 $A$ 的核 $\{x \mid A x = 0\}$，是核在坐标下的写法（[[ALG-DEF-021]]） |
| 特征子空间 $E_\lambda$ | 是 $\ker(\varphi - \lambda I)$，核的特例（[[ALG-DEF-035]]） |
| 陪域 $W$ | 像包含于 $W$，未必等于 $W$；满射才等于 |

最容易混淆的是“像等于陪域”。例如 $A = \operatorname{diag}(1, 0)$ 作为 $\mathbb{R}^2 \to \mathbb{R}^2$ 的映射，陪域是整个平面，像却只是 $x$ 轴；核是 $y$ 轴。一个映射的核和像可以有公共非零向量，例如这个例子里 $x$ 轴与 $y$ 轴只在原点相交，但一般线性变换的核与像可以相交甚至重合。

## 直觉理解

核是“信息丢失清单”：变换把哪些向量压成了零，哪些方向就完全不可恢复。核越大，一个像点对应的原像越多，映射越“不忠实”。像则是“实际产能”：定义域再大，变换也只能产出像里的向量。

以投影 $P(x, y, z) = (x, y, 0)$ 为例：核是 $z$ 轴，$z$ 方向的信息全部丢失；像是 $xy$ 平面，投影结果只能落在平面内。核与像的维数之和恰好等于定义域的维数，这不是巧合，而是 [[ALG-THM-037]] 秩-零化度定理的内容：丢多少维、保留多少维，加起来正好是进来的总维数。

把核想成“被调成静音的声道”、像想成“扬声器能放出的声音范围”，有助于理解两者的不对称：核是 $V$ 的子空间，像是 $W$ 的子空间，它们生活在不同的空间里，不能直接比较大小。

## 基本性质

- $\varphi$ 单射当且仅当 $\ker \varphi = \{0\}$：若有非零 $v \in \ker \varphi$ 且 $\varphi(u) = w$，则 $\varphi(u + v) = w$ 而 $u + v \neq u$，原像不唯一。
- $\dim \operatorname{im} \varphi$ 称为 $\varphi$ 的**秩**，$\dim \ker \varphi$ 称为**零化度**；两者之和等于 $\dim V$（[[ALG-THM-037]]）。
- $\operatorname{im} \varphi$ 由 $\varphi$ 在任意一组基上的像张成：$\operatorname{im} \varphi = \operatorname{span}\{\varphi(e_1), \ldots, \varphi(e_n)\}$，因为每个 $v$ 都是基向量的线性组合（[[ALG-DEF-025]]）。
- 对线性变换 $\varphi \in \operatorname{End}(V)$，$\varphi$ 可逆当且仅当 $\ker \varphi = \{0\}$，此时 $\varphi$ 是同构（[[ALG-DEF-030]]）。

## 链接

- 前置：[[ALG-DEF-032]] 线性映射、[[ALG-DEF-024]] 子空间、[[ALG-DEF-025]] 张成
- 核心定理：[[ALG-THM-037]] 秩-零化度定理
- 相关：[[ALG-DEF-035]] 特征值与特征向量（特征子空间是特殊的核）
- 典型计算：[[ALG-EX-015]]

## 跨专业应用

- **信号处理**：线性滤波器的核是被彻底滤除的频率或波形方向；理想低通滤波器的核包含所有高频分量，像则是保留的低频信号空间。
- **微分方程**：齐次方程 $L y = 0$ 的解空间就是算子 $L$ 的核；非齐次方程的通解 = 一个特解 + 齐次解，用核的语义说就是“一个原像加上核中任意元素”。
- **编码理论**：线性分组码常定义为校验矩阵 $H$ 的零空间，即满足 $H x = 0$ 的码字集合；码的维数是校验矩阵核的维数，纠错能力由最小距离刻画。
