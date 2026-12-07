---
tags: [概率论, Blitzstein, 习题详解, 概率公理]
科目: 概率论
类型: 习题详解
来源: "[[Blitzstein 第一章习题详解]]"
created: 2026-12-07
updated: 2026-12-07
---

# Blitzstein 第一章习题详解（概率公理）

> Exercise 43–48。对应教材 1.9 Exercises 的 Axioms of probability 部分。

## 43. 事件概率的基本不等式

**题目**：证明

$$
P(A)+P(B)-1\le P(A\cap B)\le P(A\cup B)\le P(A)+P(B).
$$

并给出每处等号成立的充要条件。

**解**：

第一步：

$$
P(A\cap B)=P(A)+P(B)-P(A\cup B)\ge P(A)+P(B)-1.
$$

等号当且仅当 $P(A\cup B)=1$，即 $A\cup B=S$（除零概率集外几乎必然）。

第二步：

由于 $A\cap B\subseteq A\cup B$，所以

$$
P(A\cap B)\le P(A\cup B).
$$

等号当且仅当 $A\cap B=A\cup B$，即 $A=B$。

第三步：

由容斥公式

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B)\le P(A)+P(B).
$$

等号当且仅当 $P(A\cap B)=0$，即 $A$ 与 $B$ 几乎必然不相交。

## 44. 差集概率

**题目**：若 $A\subseteq B$，用概率公理证明 $P(B-A)=P(B)-P(A)$。

**解**：

因为 $A\subseteq B$，可写

$$
B=A\cup(B-A),
$$

且 $A$ 与 $B-A$ 互斥。由可加性：

$$
P(B)=P(A)+P(B-A)
$$

移项即得。

## 45. 对称差

**题目**：证明

$$
P(A\triangle B)=P(A)+P(B)-2P(A\cap B).
$$

**解**：

$$
A\triangle B=(A-B)\cup(B-A),
$$

且这两部分互斥。又 $P(A-B)=P(A)-P(A\cap B)$，$P(B-A)=P(B)-P(A\cap B)$。所以

$$
P(A\triangle B)
=\bigl[P(A)-P(A\cap B)\bigr]
+\bigl[P(B)-P(A\cap B)\bigr]
=P(A)+P(B)-2P(A\cap B).
$$

## 46. 恰 k 个与至少 k 个事件发生

**题目**：设 $B_k$ 为“恰有 $k$ 个 $A_i$ 发生”，$C_k$ 为“至少有 $k$ 个 $A_i$ 发生”。用 $P(C_k)$ 和 $P(C_{k+1})$ 表示 $P(B_k)$。

**解**：

$$
B_k=C_k-C_{k+1},
$$

且 $C_{k+1}\subseteq C_k$，所以

$$
P(B_k)=P(C_k)-P(C_{k+1}).
$$

## 47. 独立事件

**题目**：

(a) 给出有限样本空间中非平凡独立事件的例子并画 Pebble World 图。

(b) 在单位正方形区域模型中，给出事件独立的几何刻画，并举独立和不独立的例子。

(c) 若 $A,B$ 独立，证明

$$
P(A\cup B)=P(A)+P(B)-P(A)P(B)=1-P(A^c)P(B^c).
$$

**解**：

(a)

取

$$
S=\{1,2,3,4\},
$$

每个点概率 $1/4$。令 $A=\{1,2\}$，$B=\{1,3\}$。则

$$
P(A)P(B)=\frac12\cdot\frac12=\frac14=P(A\cap B).
$$

Pebble World 中，$A$ 与 $B$ 各占一半面积，且交占四分之一；四个格点正好构成一个 $2\times2$ 分区，因而独立。

(b)

设 $A_1,B_1\subseteq R$。区域面积为 $|A_1|$、$|B_1|$，交为 $|A_1\cap B_1|$。独立当且仅当

$$
|A_1\cap B_1|=|A_1|\cdot|B_1|.
$$

独立例子：$A_1=(0,\frac12)\times(0,1)$，$B_1=(0,1)\times(0,\frac12)$。此时

$$
|A_1|=|B_1|=\frac12,\qquad |A_1\cap B_1|=\frac14.
$$

不独立例子：令 $A_1=B_1=(0,\frac12)\times(0,1)$。此时交面积仍为 $\frac12$，但 $|A_1||B_1|=\frac14$，故不独立。

(c)

由容斥公式和独立性：

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B)=P(A)+P(B)-P(A)P(B).
$$

又由 De Morgan：

$$
P(A\cup B)=1-P(A^c\cap B^c)=1-P(A^c)P(B^c).
$$

## 48. Arby 的非加性信念系统

**题目**：Arby 用 $P_{\text{Arby}}$ 给事件定价，且对两个互斥事件 $A,B$ 有

$$
P_{\text{Arby}}(A\cup B)\neq P_{\text{Arby}}(A)+P_{\text{Arby}}(B).
$$

说明如何利用他的买卖意愿让他必然亏钱。

**解**：

Arby 对每个事件 $E$ 愿意以 $1000P_{\text{Arby}}(E)$ 美元买卖“若 $E$ 发生可兑 1000 美元”的证书。因此若我们组合一张事件证书，就能锁定差价。

假设

$$
P_{\text{Arby}}(A\cup B)>P_{\text{Arby}}(A)+P_{\text{Arby}}(B).
$$

操作方法：

1. 向 Arby 卖出 1 张 $A\cup B$ 证书，收到 $1000P_{\text{Arby}}(A\cup B)$。
2. 从 Arby 买入 1 张 $A$ 证书和 1 张 $B$ 证书，共支付

$$
1000\bigl(P_{\text{Arby}}(A)+P_{\text{Arby}}(B)\bigr).
$$

初始现金净流入为正：

$$
1000\bigl[P_{\text{Arby}}(A\cup B)-P_{\text{Arby}}(A)-P_{\text{Arby}}(B)\bigr]>0.
$$

到期时：

- 若 $A$ 发生：卖出方需付 $1000$，但买入的 $A$ 证书兑回 $1000$，$B$ 证书为 0；净赔付为 0。
- 若 $B$ 发生：同理净赔付为 0。
- 若 $A,B$ 都不发生：所有证书均不兑付，净赔付为 0。

因此任何结果下我们都不亏，且已锁定正现金流，Arby 必然亏损。

若不等号方向相反，则反向交易：买入 $A\cup B$ 证书，卖出 $A$ 证书和 $B$ 证书，同样锁定无风险收益。
