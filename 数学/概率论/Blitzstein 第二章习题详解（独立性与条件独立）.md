---
tags: [概率论, Blitzstein, 习题详解, 独立性]
科目: 概率论
类型: 习题详解
来源: "[[Blitzstein 第二章习题详解]]"
created: 2026-12-14
updated: 2026-12-14
---

# Blitzstein 第二章习题详解（独立性与条件独立）

> Exercise 30–38。对应教材 2.11 Exercises 的 Independence and conditional independence 部分。

## 30. 三孩子年龄次序与独立性

**题目**：一家有三个孩子 A、B、C。假设所有 $3!=6$ 种年龄次序等可能。

(a) 直观讨论事件「A 比 B 大」与「A 比 C 大」是否独立。

(b) 已知 A 比 C 大，求 A 也比 B 大的概率。

**解**：

(a) 六个年龄次序中 $A>B$ 占 3 个（ABC, ACB, CAB），$A>C$ 占 3 个（ABC, ACB, BAC），交「A 是老大」占 2 个（ABC, ACB）。因此

$$
P(A>B)=\frac12,\quad P(A>C)=\frac12,\quad P(A>B\cap A>C)=\frac13.
$$

而 $P(A>B)P(A>C)=\frac14\neq\frac13$，所以**不独立**。

> [!note]
> **直观理解**：无条件时 A 比 B 大的概率是 $1/2$。一旦知道「A 比 C 大」，说明 A 的年龄倾向于偏大（A 不可能是最小的），此时 A 比 B 大的概率升到 $2/3$。两事件正相关——共用同一个 A 的年龄信息。

(b) 条件概率：

$$
P(A>B\mid A>C)=\frac{P(A>B\cap A>C)}{P(A>C)}=\frac{1/3}{1/2}=\frac23.
$$

---

## 31. 事件与自身独立

**题目**：一个事件是否可能与自身独立？如果可能，何时成立？

**解**：

事件 $A$ 与自身独立 $\iff P(A\cap A)=P(A)P(A)$，即 $P(A)=P(A)^2$。

$$
P(A)=P(A)^2\iff P(A)(1-P(A))=0\iff P(A)\in\{0,1\}.
$$

因此，**只有概率为 $0$ 或 $1$ 的平凡事件才与自身独立**。例如空事件 $\varnothing$ 或必然事件 $S$。

---

## 32. Efron 非传递骰子

**题目**：四枚非标准骰子（Efron dice）各面均匀：

$$
A:4,4,4,4,0,0\quad B:3,3,3,3,3,3\quad C:6,6,2,2,2,2\quad D:5,5,5,1,1,1
$$

每枚骰子各掷一次（结果记为 $A,B,C,D$）。

(a) 求 $P(A>B),P(B>C),P(C>D),P(D>A)$。

(b) $A>B$ 与 $B>C$ 独立吗？$B>C$ 与 $C>D$ 独立吗？解释。

**解**：

(a) 每对骰子各自 36 种等可能组合。

- $P(A>B)$：$A=4$（概率 $4/6$）胜 $B=3$；$A=0$ 败。$\displaystyle P=\frac46=\frac23$。
- $P(B>C)$：$B=3$ 胜 $C=2$（概率 $4/6$），败于 $C=6$。$\displaystyle P=\frac46=\frac23$。
- $P(C>D)$：$C=6$（概率 $2/6$）总胜 D；$C=2$（$4/6$）胜 $D=1$（D 的 $3/6$）。$\displaystyle P=\frac26+\frac46\cdot\frac36=\frac13+\frac13=\frac23$。
- $P(D>A)$：$D=5$（$3/6$）总胜 A；$D=1$（$3/6$）胜 $A=0$（$2/6$）。$\displaystyle P=\frac36+\frac36\cdot\frac26=\frac12+\frac16=\frac23$。

> [!important]
> 四枚骰子两两比较全是 $2/3$！**非传递性**：$A\succ B\succ C\succ D\succ A$ 形成一个循环，不存在「最优」骰子。

(b) 用全枚举（$6\times6\times6=216$）验算：

- $P(A>B\cap B>C)=\dfrac{96}{216}=\dfrac49=P(A>B)P(B>C)$，所以 **$A>B$ 与 $B>C$ 独立**。
- $P(B>C\cap C>D)=\dfrac{72}{216}=\dfrac13\neq\dfrac49$，所以 **$B>C$ 与 $C>D$ 不独立**。

> [!note]
> **解释**：$B=3$ 是常数，因此 $A>B\iff A=4$，$B>C\iff C=2$。而 $A$ 和 $C$ 是独立掷出的，所以 $A>B$ 与 $B>C$ 独立。但 $C>D$ 和 $B>C$ 都依赖共同的骰子 C：$B>C\iff C=2$；$C>D\iff C=6$ 或 $(C=2$ 且 $D=1)$。给定 $B>C$（即 $C=2$），$P(C>D\mid B>C)=\dfrac12$，低于无条件概率 $\dfrac23$。

---

## 33. 小镇友谊集合

**题目**：Alice、Bob 和另外 100 人（集合 $C$）。$A,B\subseteq C$ 分别是与 Alice、Bob 互为朋友的人。对 $C$ 中每个人，Alice 与其交友的概率为 $1/2$，Bob 亦然，且所有人交友状态独立。

(a) 固定 $D\subseteq C$，求 $P(A=D)$。

(b) 求 $P(A\subseteq B)$。

(c) 求 $P(A\cup B=C)$。

**解**：

(a) 对 $C$ 中每一个人，独立地以概率 $1/2$ 属于 $A$。因此对任意特定子集 $D\subseteq C$，恰好 $A=D$ 的概率为

$$
P(A=D)=\left(\frac12\right)^{100}=2^{-100}.
$$

(b) $A\subseteq B$ 要求对 $C$ 中每个人，不能出现「在 $A$ 中但不在 $B$ 中」的情况。每人独立，该情况的概率为

$$
P(每个人\notin(A\cap B^c))=1-P(A_i\cap B_i^c)=1-\frac12\cdot\frac12=\frac34.
$$

因 100 人独立，故

$$
P(A\subseteq B)=\left(\frac34\right)^{\!100}.
$$

> [!tip]
> 另一种推导：对每个人而言，$(A_i,B_i)$ 有四种等可能结果 $(0,0),(0,1),(1,0),(1,1)$，只需排除 $(1,0)$ 一种 → 合格概率 $3/4$。

(c) $A\cup B=C$ 要求 $C$ 中每个人至少被 Alice 或 Bob 交友。每人独立的合格概率为

$$
P(A_i\cup B_i)=1-\frac12\cdot\frac12=\frac34.
$$

因此

$$
P(A\cup B=C)=\left(\frac34\right)^{\!100}.
$$

> [!note]
> (b) 和 (c) 答案相同，可由对称性理解：$A\subseteq B\iff B^c\subseteq A^c$，而 $(A^c,B^c)$ 的联合分布与 $(A,B)$ 相同，故 $P(B^c\subseteq A^c)=P(A\subseteq B)$；又 $A\cup B=C\iff A^c\cap B^c=\varnothing\iff B^c\subseteq A$，数量上也等于 $(3/4)^{100}$。

---

## 34. 好/坏司机的事故独立性

**题目**：司机有两种类型。$G$ = 好司机，$A$ = 明年出事故，$B$ = 后年出事故。设 $P(G)=g$，$P(A\mid G)=P(B\mid G)=p_1$，$P(A\mid G^c)=P(B\mid G^c)=p_2$，且 $p_1<p_2$。给定司机类型后 $A$ 与 $B$ 条件独立。

(a) 直观说明 $A$ 和 $B$ 是否独立。

(b) 求 $P(G\mid A^c)$。

(c) 求 $P(B\mid A^c)$。

**解**：

(a) **不独立，正相关**。出一次事故并不能直接导致下一次事故，但它提供了司机是「坏司机」的证据；坏司机的事故率更高，因此 $A$ 的发生会提升 $B$ 的概率。由全概率公式：

$$
P(A\cap B)=g\,p_1^2+(1-g)\,p_2^2,\qquad
P(A)P(B)=\bigl(g p_1+(1-g)p_2\bigr)^2.
$$

两式相减：

$$
P(A\cap B)-P(A)P(B)=g(1-g)(p_1-p_2)^2>0,
$$

因为 $0<g<1$ 且 $p_1\neq p_2$。因此 $P(A\cap B)>P(A)P(B)$——正相关。

(b) 由条件独立：

$$
P(A^c\mid G)=1-p_1,\quad P(A^c\mid G^c)=1-p_2.
$$

全概率：

$$
P(A^c)=g(1-p_1)+(1-g)(1-p_2).
$$

由 Bayes 公式：

$$
P(G\mid A^c)=\frac{P(A^c\mid G)P(G)}{P(A^c)}=
\frac{g(1-p_1)}{g(1-p_1)+(1-g)(1-p_2)}.
$$

(c) 类似地，

$$
\begin{aligned}
P(B\cap A^c)
&=g\,P(B\cap A^c\mid G)+(1-g)\,P(B\cap A^c\mid G^c) \\[2mm]
&=g\,p_1(1-p_1)+(1-g)\,p_2(1-p_2).
\end{aligned}
$$

因此

$$
P(B\mid A^c)=\frac{g\,p_1(1-p_1)+(1-g)\,p_2(1-p_2)}{g(1-p_1)+(1-g)(1-p_2)}.
$$

> [!warning]
> 有人可能误以为给定「没出事故」后 $A$ 与 $B$ 也独立——事实不然。$A^c$ 给出司机更可能是好司机的信息，因此仍保留正关联。（$B$ 在 $A^c$ 下的条件概率一般 $\neq P(B)$。）

---

## 35. 两局象棋的条件独立

**题目**：与陌生对手下两局棋。对手等可能为初学者 / 中级 / 大师，单局胜率分别为 90%、50%、30%。给定对手水平后，各局结果独立。

(a) 第一局获胜的概率？

(b) 已知第一局获胜，第二局也获胜的概率？

(c) 解释「各局结果独立」与「给定对手水平后条件独立」的区别。哪种假设更合理？

**解**：

(a) 设 $W_i$ 为第 $i$ 局获胜，对手水平 $L\in\{\text{B,I,M}\}$ 等可能。由全概率：

$$
P(W_1)=\frac13(0.9+0.5+0.3)=\frac{1.7}{3}=\frac{17}{30}\approx0.567.
$$

(b) 给定水平后独立，故 $P(W_1\cap W_2\mid L)=P(W_1\mid L)\,P(W_2\mid L)$。联合概率：

$$
P(W_1\cap W_2)=\frac13(0.9^2+0.5^2+0.3^2)=\frac13(0.81+0.25+0.09)=\frac{1.15}{3}=\frac{23}{60}.
$$

因此

$$
P(W_2\mid W_1)=\frac{P(W_1\cap W_2)}{P(W_1)}=\frac{23/60}{17/30}=\frac{23}{34}\approx0.6765.
$$

> [!tip]
> 获胜后对手是最弱初学者的后验概率升高（比例变为 $9/17$，高于先验的 $1/3$），拉高了第二局胜率。

(c) 区别对比：

| 假设 | 含义 | $P(W_2\mid W_1)$ |
|---|---|---|
| 无条件独立 | $P(W_2\mid W_1)=P(W_2)=\dfrac{17}{30}\approx0.567$ | 不会因首局结果更新信念 |
| 条件独立 | $P(W_2\mid W_1)=\dfrac{23}{34}\approx0.676$ | 通过对手水平的后验分布间接关联 |

> [!important]
> **条件独立更合理**。两局结果之间的关联源自共同的对手水平（一个潜变量）；一旦固定水平，不同局的结果没有额外关联。而无条件独立忽略了这一共同原因，低估了两局结果的正相关性。这就是 Bayes 推断中潜变量导致边缘依赖的典型现象。

---

## 36. Berkson 悖论

**题目**：

(a) 在全体大学申请者中，棒球能力与数学成绩独立。某大学只录取「棒球好 **或** 数学好」的人。直观解释为什么在录取学生中，数学好与棒球好呈**负相关**。

(b) 证明：若 $A,B$ 独立且 $C=A\cup B$，且 $P(A\cap B)>0,\;P(A\cup B)<1$，则

$$
P(A\mid B,C)<P(A\mid C).
$$

这一现象称为 **Berkson's paradox**（尤其在录取入学、入院等情境中）。

**解**：

(a) 录取条件本身就是「数学好 **或** 棒球好」。在被录取的人群中，如果你已经知道某人数学好，那么 TA 通过「数学好」这一条件已经被录取了，**不再需要**棒球好；反之，数学不好的人必须靠棒球好才能被录取。因此，给定录取，数学好会降低棒球好的概率——两属性在录取子集中呈负相关。

> [!note]
> 这就像在「要么高富要么白帅」的相亲池里，高富和白帅从整体独立变成了子集中的张力——一个条件被满足就降低了另一个的必要性。

(b) 由于 $B\subseteq C$，有 $B\cap C=B$，而 $A\cap B\subseteq C$，故 $A\cap B\cap C=A\cap B$。因此

$$
P(A\mid B,C)=\frac{P(A\cap B\cap C)}{P(B\cap C)}=\frac{P(A\cap B)}{P(B)}=P(A).
$$

（最后一步用了 $A,B$ 独立。）

又 $A\subseteq C$（因为 $C=A\cup B$），因此 $A\cap C=A$，且

$$
P(A\mid C)=\frac{P(A\cap C)}{P(C)}=\frac{P(A)}{P(A\cup B)}.
$$

由于 $P(A\cup B)<1$ 且 $P(A)>0$（由 $P(A\cap B)>0$ 和独立性推得 $P(A)>0$），

$$
P(A\mid C)=\frac{P(A)}{P(A\cup B)}>P(A)=P(A\mid B,C).
$$

因此 $P(A\mid B,C)<P(A\mid C)$——给定 $C$ 后，$B$ 的发生**降低**了 $A$ 的概率。

---

## 37. 两种疾病与怪异症状

**题目**：两种不同疾病 $D_1,D_2$ 都会导致某种怪异症状 $W$——只要有任一种病就会有症状。$D_1$ 与 $D_2$ **独立**，$P(D_j)=p_j$，$0<p_j<1$。没有这两种病的人也有概率 $w_0$ 出现症状。记 $q_j=1-p_j$。

(a) 求 $P(W)$。

(b) 求 $P(D_1\mid W),P(D_2\mid W),P(D_1,D_2\mid W)$。

(c) 代数判定 $D_1$ 和 $D_2$ 在给定 $W$ 下是否条件独立。

(d) 本题仅设 $w_0=0$。用清晰直观的文字解释此时 $D_1$ 和 $D_2$ 在给定 $W$ 下是否条件独立。

**解**：

(a) 按全概率，以 $(D_1,D_2)$ 四种组合分类：

$$
\begin{aligned}
P(W)
&=P(D_1,D_2)\cdot1+P(D_1,D_2^c)\cdot1+P(D_1^c,D_2)\cdot1+P(D_1^c,D_2^c)\cdot w_0 \\[2mm]
&=p_1p_2+p_1q_2+q_1p_2+q_1q_2\,w_0 \\[2mm]
&=1-q_1q_2+q_1q_2\,w_0
=1-q_1q_2(1-w_0).
\end{aligned}
$$

等价形式：$P(W)=p_1+p_2-p_1p_2+q_1q_2w_0$。

(b) 对于 $D_1$：$D_1\subseteq W$（有病必然有症状），因此 $D_1\cap W=D_1$。

$$
P(D_1\mid W)=\frac{P(D_1\cap W)}{P(W)}=\frac{p_1}{P(W)}.
$$

同理，

$$
P(D_2\mid W)=\frac{p_2}{P(W)},\qquad
P(D_1,D_2\mid W)=\frac{p_1p_2}{P(W)}.
$$

其中 $P(W)=1-q_1q_2(1-w_0)$。

(c) 条件独立要求 $P(D_1,D_2\mid W)=P(D_1\mid W)P(D_2\mid W)$，即

$$
\frac{p_1p_2}{P(W)}=\frac{p_1p_2}{P(W)^2}
\iff P(W)=1\quad(\text{因 }p_1p_2>0).
$$

而 $P(W)=1\iff q_1q_2(1-w_0)=0\iff w_0=1$（因为 $q_1,q_2>0$）。因此

$$
\boxed{\text{除 }w_0=1\text{ 的退化情形外，}D_1\text{ 与 }D_2\text{ 在给定 }W\text{ 下不条件独立。}}
$$

进一步计算依赖方向——两式之差：

$$
\begin{aligned}
P(D_1,D_2\mid W)-P(D_1\mid W)P(D_2\mid W)
&=\frac{p_1p_2}{P(W)}-\frac{p_1p_2}{P(W)^2}
=-\frac{p_1p_2\,q_1q_2(1-w_0)}{P(W)^2}<0.
\end{aligned}
$$

因此给定 $W$ 时 $D_1$ 和 $D_2$ 呈**负相关**（这与 Berkson 悖论如出一辙）。

> [!important]
> $w_0=1$ 时 $P(W)=1$，此时条件独立性退化为无条件独立性——所有人都必定有症状，$W$ 不提供任何信息，$D_1$ 和 $D_2$ 恢复原始独立关系。

(d) $w_0=0$ 时，$W$ 精确等价于 $D_1\cup D_2$——有症状 = 至少有其中一种病。此时

$$
P(D_2\mid W)=\frac{p_2}{p_1+p_2-p_1p_2},\qquad
P(D_2\mid W,D_1)=P(D_2\mid D_1)=p_2\quad(\text{无条件独立}).
$$

由于 $p_1+p_2-p_1p_2<1$，所以 $P(D_2\mid W)>p_2=P(D_2\mid W,D_1)$。

> [!note]
> **直观解释**：症状 $W$ 的发生只需至少一种病。在没有其他信息时，$D_2$ 在一定程度上可能是症状的原因。但一旦你知道了 $D_1$ 已存在，$D_1$ **充分解释了症状**——它「抢走了」$D_2$ 的解释力。因此给定 $W$ 下 $D_1$ 会降低 $D_2$ 的概率——不独立，且呈负关联。这是 **explaining away** 现象的经典实例。

---

## 38. Naive Bayes 垃圾邮件分类器

**题目**：设计一个基于 100 个关键词的垃圾邮件过滤器。设

- $p=P(\text{spam})$（邮件为垃圾邮件的先验概率）
- $p_j=P(W_j\mid\text{spam})$（垃圾邮件含第 $j$ 个词的概率）
- $r_j=P(W_j\mid\text{not spam})$（正常邮件含第 $j$ 个词的概率）

假设 $W_1,\dots,W_{100}$ 在给定 spam 下条件独立，且给定非 spam 下也条件独立（这就是 **naive Bayes classifier** 的核心假设）。一封新邮件恰好包含第 23、64、65 个词，不含其余 97 个词。求该邮件为垃圾邮件的后验概率。

**解**：

记证据为

$$
E=W_1^c\cap\cdots\cap W_{22}^c\cap W_{23}\cap W_{24}^c\cap\cdots\cap W_{63}^c\cap W_{64}\cap W_{65}\cap W_{66}^c\cap\cdots\cap W_{100}^c.
$$

由条件独立假设，对 spam 和 non-spam 分别写出 likelihood：

$$
\begin{aligned}
P(E\mid\text{spam})&=p_{23}\,p_{64}\,p_{65}\!\prod_{\substack{j=1\\j\notin\{23,64,65\}}}^{100}(1-p_j), \\[4mm]
P(E\mid\text{not spam})&=r_{23}\,r_{64}\,r_{65}\!\prod_{\substack{j=1\\j\notin\{23,64,65\}}}^{100}(1-r_j).
\end{aligned}
$$

由 Bayes 公式：

$$
\boxed{
P(\text{spam}\mid E)=
\frac{p\; \displaystyle p_{23}p_{64}p_{65}\!\prod_{j\notin\{23,64,65\}}\!\!(1-p_j)}
{p\; \displaystyle p_{23}p_{64}p_{65}\!\prod_{j\notin\{23,64,65\}}\!\!(1-p_j)
\;+\;
(1-p)\; \displaystyle r_{23}r_{64}r_{65}\!\prod_{j\notin\{23,64,65\}}\!\!(1-r_j)}
}.
$$

> [!tip]
> 分母是 $P(E)=P(E\mid\text{spam})P(\text{spam})+P(E\mid\text{not spam})P(\text{not spam})$。naive Bayes 的威力在于：只需估计 $2\times100+1=201$ 个参数（$p$ + 各 $p_j$ 和 $r_j$），而非 $2^{100}$ 个联合条件概率。这也是为何在实践中即使条件独立假设不完全成立，naive Bayes 仍能有效工作。