---
tags: [概率论, 组合数学, 计数原理, 容斥原理, 双射, 练习题, MIT]
科目: 概率论
类型: 习题集
created: 2026-12-11
updated: 2026-12-11
---

# MIT 组合数学公开课练习题（计数与组合证明）

> **配套视频**
> - [[MIT 组合数学公开课（计数原理）]]（第 16 集）
> - [[MIT 组合数学公开课（容斥原理与双射法则）]]（第 17 集）
>
> **来源说明**：这两集对应 MITx 18.310x（Zvonko Martinjak 主讲）的 *Counting Principles* / *Combinatorial Proofs* 两讲。MITx 上的原始 Problem Set 未公开，所以下面按视频主题，从 MIT OCW 上**同门课程的官方作业**里挑题重组；每题标注出处，末尾附英文原卷链接。

## 一、鸽巢原理（第 16 集前半）

### 练习 1（整除关系）

> 出处：18.200 Spring 2024，HW1，第 1(b) 题

证明：任意 $41$ 个 $1$ 到 $80$ 之间的整数中，必有一个数整除另一个。

### 练习 2（平方和同余）

> 出处：18.200 Spring 2024，HW1，第 1(c) 题

设 $a,b$ 为整数。证明 $a^2+b^2$ 除以 $4$ 的余数不可能是 $3$。

### 练习 3（随机子集）

> 出处：18.200 Spring 2024，HW1，第 1(d) 题

从 $\{1,2,\dots,n\}$ 中独立地以概率 $1/2$ 选取每个元素，得到随机子集 $X$。证明：$X$ 中元素之和为奇数的概率等于 $1/2$。

### 练习 4（有理逼近）

> 出处：18.200 Spring 2024，HW1，第 1(e) 题

设 $x$ 为无理数，$n$ 为正整数。证明存在有理数 $p/q$（$1\le q\le n$），使

$$
\left|x-\frac{p}{q}\right|\le \frac{1}{nq}.
$$

提示：考虑 $qx-\lfloor qx\rfloor$ 这组小数部分，用鸽巢原理。

### 练习 5（黑板上的鸽子）

> 出处：18.310 Fall 2013，HW2，第 2 题

教室里有 6 块黑板。一个学期共 36 次课，每次课老师会在若干块黑板上画鸽子（也可能一块都不画）。证明：必存在两次课和三块黑板，使得这三块黑板在**这两次课中要么都是空的、要么都画了鸽子**。

## 二、加法 / 乘法 / 除法 / 双射规则（第 16 集后半）

### 练习 6（棋盘上的车）

> 课堂例题变体

在 $m\times n$ 的棋盘上放 $k$ 个互不攻击的车（同一行、同一列至多一个），共有多少种放法？

### 练习 7（圆桌与密码）

> 课堂例题变体

(a) $n$ 个人围圆桌就坐，旋转后重合视为同一种坐法，共有多少种？

(b) 某系统密码为 8 位，每位可取 26 个小写字母或 10 个数字。可组成的密码总数是多少？

## 三、组合证明与双射（第 17 集）

### 练习 8（双重计数恒等式）

> 出处：18.200 Spring 2024，HW3，第 7 题

用"算两次"（double counting）证明下列恒等式，其中 $m,n,k,r$ 为非负整数：

(a) $\dfrac{1}{n+1}\binom{2n}{n}=\dfrac{1}{2n+1}\binom{2n+1}{n}$

(b) $\displaystyle\sum_{k=0}^{n} k\binom{n}{k}=n\,2^{n-1}$

(c) $\displaystyle\sum_{k=0}^{r}\binom{m}{k}\binom{n}{r-k}=\binom{m+n}{r}$（Vandermonde 恒等式）

### 练习 9（竞赛图的哈密顿路径）

> 出处：18.310 Fall 2013，HW3，第 2 题

竞赛图是完全图给每条边定一个方向后得到的图。证明：对任意 $n$，存在竞赛图，其哈密顿路径条数至少为

$$
\frac{n!}{2^{n-1}}.
$$

提示：概率方法——随机给每条边定向，算期望。

### 练习 10（非交叉匹配与 Catalan 数）

> 出处：18.310 Fall 2013，HW3，第 5 题

圆周上等距排列 $2n$ 个带标号的点，用 $n$ 条弦把它们两两配对；若任意两条弦都不相交，则称为一个**非交叉匹配**。求非交叉匹配的个数（用 $n$ 表示），并对 $n=1,2,3$ 验证。

提示：构造到 Dyck 路径的双射。

### 练习 11（二叉树的叶子数）

> 出处：18.310 Fall 2013，Ch6 讲义中的 "do it!"

每个内部结点恰有 2 个孩子的二叉树，若有 $n$ 个内部结点，证明它恰有 $n+1$ 片叶子。

## 四、容斥原理

第 17 集开头的容斥部分，配套练习见 [[Blitzstein 第一章习题详解#Inclusion-exclusion]] 的 Exercise 49–55。其中第 49、50 题（掷骰至少缺一个点数、发牌至少缺一种花色）就是容斥的标准题型。

## 答案与提示

| 题 | 答案 / 思路 |
|:--:|---|
| 1 | 每个数写成 $2^a\cdot m$（$m$ 为奇数）。$1\sim80$ 中只有 40 个奇数，41 个数必有两个奇数部分相同，小的整除大的。 |
| 2 | 平方模 4 只能取 $0,1$，故 $a^2+b^2\equiv 0,1,2 \pmod 4$，不可能为 $3$。 |
| 3 | 双射 $X\mapsto X\triangle\{1\}$ 把"和为奇"与"和为偶"的子集一一对应。 |
| 4 | 对 $0,\{x\},\{2x\},\dots,\{nx\}$ 共 $n+1$ 个小数部分用鸽巢原理，同落在一个长度 $1/n$ 的区间内，作差即得。 |
| 5 | 反证：若任意两次课在不超过 2 块黑板上一致，则 36 个 6 位 0-1 向量两两汉明距离 $\ge 4$；但长度 6、最小距离 4 的二元码最多 4 个（Plotkin 界），矛盾。 |
| 6 | 先选 $k$ 行、$k$ 列：$\binom{m}{k}\binom{n}{k}$，再做配对：$k!$。答案 $\binom{m}{k}\binom{n}{k}k!$。 |
| 7 | (a) $(n-1)!$；(b) $36^{8}$。 |
| 8 | (a) 两边都等于 Catalan 数 $C_n$；(b) 数"从 $n$ 人中选一个小组并指定组长"的两种方式；(c) 按第一个集合取 $k$ 个元素分类。 |
| 9 | 随机定向下，任一固定排列成为哈密顿路径的概率为 $2^{-(n-1)}$，故期望条数为 $n!/2^{n-1}$，取使期望达到的竞赛图即可。 |
| 10 | $C_n=\dfrac{1}{n+1}\binom{2n}{n}$。从左往右扫描：区间的左端点记"上"、右端点记"下"，得到 Dyck 路径；反过来按配对括号还原。 |
| 11 | 对 $n$ 归纳：把一片叶子换成"一个内部结点 + 两片叶子"，内部结点数 $+1$、叶子数 $+1$。 |

## 原始资料

- [18.200 Spring 2024 课程主页](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/)
- [18.200 HW1（鸽巢题）](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/resources/mit18_200_s24_pset01_pdf/)
- [18.200 HW3（双重计数题）](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/resources/mit18_200_s24_pset03_pdf/)
- [18.310 Fall 2013 课程主页](https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/)
- [18.310 Fall 2013 HW2（黑板鸽子）](https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/resources/mit18_310f13_homework2/)
- [18.310 Fall 2013 HW3（竞赛图、非交叉匹配）](https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/resources/mit18_310f13_homework3/)
- [18.310 Fall 2013 HW3 解答](https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/resources/mit18_310f13_homework3sol/)
- [18.310 Fall 2013 Ch6 讲义 Counting, Coding, Sampling](https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/resources/mit18_310f13_ch6/)

## 相关笔记

- [[MIT 组合数学公开课（计数原理）]]
- [[MIT 组合数学公开课（容斥原理与双射法则）]]
- [[Blitzstein 第一章习题详解#Counting]]
- [[Blitzstein 第一章习题详解#Inclusion-exclusion]]
