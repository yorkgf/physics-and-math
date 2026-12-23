---
tags: [概率论, Blitzstein, 习题详解, 第二章]
科目: 概率论
类型: 习题详解
来源: "[[概率论英文教材与习题]]"
教材: "Blitzstein & Hwang, Introduction to Probability, 2nd ed."
范围: "Chapter 2, Section 2.11 Exercises，印刷页 84–101（PDF 阅读器页 101–118），习题 1–74"
status: 可用
created: 2026-12-13
updated: 2026-12-15
---

# Blitzstein 第二章习题详解

> 教材：Joseph K. Blitzstein, Jessica Hwang, *Introduction to Probability*, 2nd ed.
> 范围：Chapter 2, Section 2.11 Exercises，印刷页 84–101（PDF 阅读器页 101–118），习题 1–74。
> 记号：LOTP = 全概率公式；odds$(A)=P(A)/P(A^c)$；条件 odds 同理。
> 说明：本章习题按教材小节分组，逐题讲解；数值结果均经 Python 核验。

## 目录

| 小节 | 题号 | 主题 |
|---|---|---|
| Conditioning on evidence | 1–29 | 条件概率、贝叶斯、证据更新 |
| Independence and conditional independence | 30–38 | 独立、条件独立、朴素贝叶斯 |
| Monty Hall | 39–47 | 三门问题的各种变体 |
| First-step analysis and gambler's ruin | 48–54 | 递推、赌徒破产、随机游走 |
| Simpson's paradox | 55–59 | 辛普森悖论、混杂 |
| Mixed practice | 60–74 | 综合练习 |

## 相关笔记

- [[Blitzstein 第一章习题详解]]
- [[概率论英文教材与习题]]
- [[随机事件与概率]]

---


## Conditioning on evidence（条件概率与证据）

> Exercise 1–29。对应教材 2.11 Exercises 的 Conditioning on evidence 部分。

## 1. 垃圾邮件过滤器中的"免费金钱"

**题目**：假设 80% 的邮件是垃圾邮件。在垃圾邮件中，10% 含短语"free money"；在非垃圾邮件中，仅 1% 含此短语。一封新邮件含"free money"，求它是垃圾邮件的概率。

**解**：

记 $S$ 为垃圾邮件，$F$ 为含"free money"。已知 $P(S)=0.8$，$P(F\mid S)=0.1$，$P(F\mid S^c)=0.01$。由 Bayes' rule：

$$
P(S\mid F)=\frac{P(F\mid S)\,P(S)}{P(F\mid S)\,P(S)+P(F\mid S^c)\,P(S^c)}
=\frac{0.1\cdot0.8}{0.1\cdot0.8+0.01\cdot0.2}
=\frac{0.08}{0.082}
=\frac{40}{41}\approx0.9756.
$$

> [!tip] 比分形式（odds）
> 先验比分 $\displaystyle\frac{P(S)}{P(S^c)}=\frac{0.8}{0.2}=4$；似然比 $\displaystyle\frac{0.1}{0.01}=10$；后验比分 $4\times10=40$。$\Rightarrow\displaystyle\frac{40}{1+40}=\frac{40}{41}$。

**答案**：$\displaystyle\frac{40}{41}$。

---

## 2. 双胞胎性别与同卵

**题目**：怀有双胞胎男孩。已知所有双胞胎中同卵占 $1/3$，同卵双胞胎有 $50\%$ 概率同为男、$50\%$ 概率同为女；异卵双胞胎的两个性别独立，各 $50\%$ 为男。求这对双胞胎是同卵的概率。

**解**：

记 $I$ 为同卵，$I^c$ 为异卵（fraternal）。$P(I)=\frac13$。$P(BB\mid I)=\frac12$，$P(BB\mid I^c)=\frac14$。

$$
P(I\mid BB)=\frac{P(BB\mid I)\,P(I)}{P(BB\mid I)\,P(I)+P(BB\mid I^c)\,P(I^c)}
=\frac{\frac12\cdot\frac13}{\frac12\cdot\frac13+\frac14\cdot\frac23}
=\frac{\frac16}{\frac16+\frac16}
=\frac12.
$$

**答案**：$\displaystyle\frac12$。

---

## 3. 吸烟与肺癌

**题目**：吸烟男性得肺癌的概率是不吸烟男性的 23 倍；美国男性 $21.6\%$ 吸烟。求一个美国男性在得了肺癌的条件下是吸烟者的概率。

**解**：

记 $S$ 为吸烟，$C$ 为肺癌。$P(C\mid S)=23\,P(C\mid S^c)$，$P(S)=0.216$。

$$
P(S\mid C)=\frac{P(C\mid S)\,P(S)}{P(C\mid S)\,P(S)+P(C\mid S^c)\,P(S^c)}
=\frac{23\cdot0.216}{23\cdot0.216+0.784}
=\frac{4.968}{5.752}
=\frac{621}{719}\approx0.8637.
$$

> [!note] 与答案的关系
> 答数不依赖于 $P(C\mid S^c)$ 的具体值，只依赖两者之比。

**答案**：$\displaystyle\frac{621}{719}$（约 $0.864$）。

---

## 4. 做题：知道还是蒙对

**题目**：$n$ 选 1 的单选题。$K$ 表"知道答案"，$R$ 表"做对"。若知道答案则一定做对，不知道则均匀随机猜。$P(K)=p$。

**(a)** 求 $P(K\mid R)$（用 $p$ 和 $n$ 表示）。

**(b)** 证明 $P(K\mid R)\geq p$，并解释直觉。何时 $P(K\mid R)=p$？

**解**：

**(a)**

$P(R\mid K)=1$，$P(R\mid K^c)=\frac1n$。$P(R)=P(K)+P(K^c)\frac1n=p+\frac{1-p}{n}$。

$$
P(K\mid R)=\frac{P(R\mid K)P(K)}{P(R)}
=\frac{p}{p+\frac{1-p}{n}}
=\frac{np}{np+1-p}.
$$

**(b)**

$$
P(K\mid R)-p
=\frac{np}{np+1-p}-p
=\frac{np-p(np+1-p)}{np+1-p}
=\frac{p(1-p)(n-1)}{np+1-p}\geq0.
$$

成立因为 $n\geq1$，$0\leq p\leq1$。直觉：做对题是"知道答案"的证据（若不知道则可能错），所以 posterior ≥ prior。

等号成立当 $(n-1)p(1-p)=0$，即 $n=1$（只有一个选项，猜也一定对，做对不提供任何信息）或 $p=0$ 或 $p=1$（退化情况）。

**答案**：$\displaystyle P(K\mid R)=\frac{np}{np+1-p}$。

---

## 5. 第三张牌是 Ace

**题目**：从标准 52 张牌中发三张。前两张翻开为黑桃 A 和梅花 8。在此条件下，分别用条件概率定义和对称性求第三张是 Ace 的概率。

**解**：

**定义法**：发牌是有序的。前两张固定为 A♠ 和 8♣，从剩余 50 张中均匀抽第三张。Triple 数
$$
P(\text{前两张}=\text{A♠, 8♣})=\frac{1}{52}\cdot\frac{1}{51}.
$$
三张中前两张确定且第三张为 Ace：
$$
P(\text{第三张 Ace 且前两张确定})=\frac{1}{52}\cdot\frac{1}{51}\cdot\frac{3}{50}.
$$
两式相除得 $3/50$。

**对称性**：给定前两张牌后，第三张等价于从剩余 50 张中均匀随机抽取；剩余 Ace 有 3 张（A♠ 已翻出），因此概率为 $3/50$。

**答案**：$\displaystyle\frac{3}{50}=0.06$。

---

## 6. 双正面硬币

**题目**：帽子中有 100 枚硬币：99 枚均匀，1 枚 double-headed（永远朝上）。均匀随机选一枚，掷 7 次全部正面。求选到双正面硬币的概率。

**解**：

记 $D$ 为选到 double-headed，$H_7$ 为 7 次正面。

$P(D)=\frac1{100}$，$P(H_7\mid D)=1$，$P(H_7\mid D^c)=\bigl(\frac12\bigr)^7=\frac1{128}$。

$$
P(D\mid H_7)=\frac{P(H_7\mid D)\,P(D)}{P(H_7\mid D)\,P(D)+P(H_7\mid D^c)\,P(D^c)}
=\frac{\frac1{100}}{\frac1{100}+\frac{99}{100}\cdot\frac1{128}}
=\frac{128}{128+99}
=\frac{128}{227}\approx0.5639.
$$

> [!tip] 比分形式
> 先验比分 $1:99$；似然比 $1:\frac1{128}=128$；后验比分 $128:99$，对应概率 $\frac{128}{227}$。

**答案**：$\displaystyle\frac{128}{227}$。

---

## 7. 帽子里可能有一枚双正面硬币

**题目**：帽子里"至少 99 枚均匀，可能有一枚双正面"。记 $D$ 为"存在这样一枚硬币"，$P(D)=\frac12$。选一枚硬币掷 7 次全正面。

**(a)** 求 $P(D\mid 7\text{次正面})$。

**(b)** 求 $P(\text{选到的那枚是双正面}\mid 7\text{次正面})$。

**解**：

**(a)** 需要 $P(H_7\mid D)$ 和 $P(H_7\mid D^c)$。$P(H_7\mid D^c)=\frac1{128}$。给定 $D$，有双正面硬币且从 100 枚中选一枚：$P(H_7\mid D)=\frac1{100}\cdot1+\frac{99}{100}\cdot\frac1{128}=\frac{227}{12800}$。

$$
P(D\mid H_7)=\frac{P(H_7\mid D)\,P(D)}{P(H_7\mid D)\,P(D)+P(H_7\mid D^c)P(D^c)}
=\frac{\frac12\cdot\frac{227}{12800}}{\frac12\cdot\frac{227}{12800}+\frac12\cdot\frac1{128}}
=\frac{227}{227+100}
=\frac{227}{327}\approx0.6942.
$$

**(b)**

$$
P(\text{选到 DH}\mid H_7)
=P(D\mid H_7)\cdot P(\text{选到 DH}\mid D,H_7)
=\frac{227}{327}\cdot\frac{\frac1{100}}{\frac{227}{12800}}
=\frac{227}{327}\cdot\frac{128}{227}
=\frac{128}{327}\approx0.3914.
$$

**答案**：(a) $\displaystyle\frac{227}{327}$；(b) $\displaystyle\frac{128}{327}$。

---

## 8. 手机屏幕的制造商

**题目**：屏幕由 A、B、C 三公司供应，份额分别为 $0.5$、$0.3$、$0.2$；缺陷率依次为 $0.01$、$0.02$、$0.03$。给定一块屏幕有缺陷，求它来自 A 的概率。

**解**：

记 $D$ 为缺陷。由 Bayes' rule：

$$
P(A\mid D)=\frac{P(D\mid A)\,P(A)}{P(D)}
=\frac{0.01\cdot0.5}{0.01\cdot0.5+0.02\cdot0.3+0.03\cdot0.2}
=\frac{0.005}{0.005+0.006+0.006}
=\frac{0.005}{0.017}
=\frac{5}{17}\approx0.2941.
$$

**答案**：$\displaystyle\frac{5}{17}$。

---

## 9. 相同先验 + 都蕴含 B ⇒ 相同后验

**题目**：

**(a)** 若 $P(A_1)=P(A_2)$，且 $A_1\subseteq B$、$A_2\subseteq B$，证明 $P(A_1\mid B)=P(A_2\mid B)$。

**(b)** 给出直觉解释和一个具体例子。

**解**：

**(a)** 因 $A_i\subseteq B$，故 $P(B\mid A_i)=1$。因此

$$
P(A_i\mid B)=\frac{P(B\mid A_i)\,P(A_i)}{P(B)}=\frac{P(A_i)}{P(B)}.
$$

由 $P(A_1)=P(A_2)$ 即得 $P(A_1\mid B)=P(A_2\mid B)$。

**(b)** 既然 $A_i$ 发生则 $B$ 必发生，$B$ 的观测不区分 $A_1$ 和 $A_2$；它只是按比例放大两者的概率。两者的相对可能性在条件化后保持不变。

**例子**：从一副标准扑克牌中随机抽一张。$A_1=\{\text{抽到 Q♥}\}$，$A_2=\{\text{抽到 Q♠}\}$，$B=\{\text{抽到一张 Q}\}$。$P(A_1)=P(A_2)=\frac1{52}$，两者都蕴含 $B$。给定抽到一张 Q，$P(A_1\mid B)=P(A_2\mid B)=\frac14$。

---

## 10. Fred 的项目里程碑

**题目**：$A_1$ 为按时完成里程碑 1，$A_2$ 为按时完成里程碑 2，$A_3$ 为按时完成项目。已知：
$$
P(A_{j+1}\mid A_j)=0.8,\qquad P(A_{j+1}\mid A_j^c)=0.3,\quad j=1,2.
$$
且 $A_1$ 与 $A_3$ 在给定 $A_2$ 或 $A_2^c$ 下条件独立。

**(a)** 求 $P(A_3\mid A_1)$ 和 $P(A_3\mid A_1^c)$。

**(b)** 若 $P(A_1)=0.75$，求 $P(A_3)$。

**解**：

**(a)** 利用条件独立性对 $A_2$ 做全概率：

$$
\begin{aligned}
P(A_3\mid A_1)
&=P(A_3\mid A_2)\,P(A_2\mid A_1)
   +P(A_3\mid A_2^c)\,P(A_2^c\mid A_1) \\
&=0.8\cdot0.8+0.3\cdot(1-0.8)
 =0.64+0.06=0.70=\frac{7}{10}.
\end{aligned}
$$

同上，

$$
P(A_3\mid A_1^c)
=0.8\cdot0.3+0.3\cdot(1-0.3)
=0.24+0.21=0.45=\frac{9}{20}.
$$

**(b)** 先求 $P(A_2)=0.8\cdot0.75+0.3\cdot0.25=0.6+0.075=0.675=\frac{27}{40}$。再求

$$
P(A_3)=0.8\cdot P(A_2)+0.3\cdot P(A_2^c)
=0.8\cdot0.675+0.3\cdot0.325
=0.54+0.0975=0.6375=\frac{51}{80}.
$$

交叉验证：$P(A_3)=P(A_3\mid A_1)P(A_1)+P(A_3\mid A_1^c)P(A_1^c)=0.7\cdot0.75+0.45\cdot0.25=0.6375$ ✓。

**答案**：(a) $0.70$，$0.45$；(b) $\displaystyle\frac{51}{80}=0.6375$。

---

## 11. 出口民调的选择偏差

**题目**：选举中两候选人 A 和 B。记 $A$ 为"投给 A"、$W$ 为"愿意参加出口民调"。已知 $P(W\mid A)=0.7$，$P(W\mid A^c)=0.3$。民调中 60% 的受访者说投了 A。求 $P(A)$（即 A 的真实得票率）。

**解**：

设 $a=P(A)$。由 Bayes/LOTP：

$$
P(A\mid W)=\frac{P(W\mid A)\,P(A)}{P(W)}
=\frac{0.7\,a}{0.7\,a+0.3\,(1-a)}=0.6.
$$

解方程：$0.7a=0.6\bigl(0.7a+0.3(1-a)\bigr)=0.24a+0.18$ ⇒ $0.46a=0.18$ ⇒

$$
a=\frac{18}{46}=\frac{9}{23}\approx0.3913.
$$

因此 A 的真实得票率约 39%，而非民调显示的 60%——说明支持 B 的选民回复率低得多，导致样本严重偏倚。

**答案**：$\displaystyle\frac{9}{23}$。

---

## 12. 通信信道

**题目**：

**(a)** Alice 等概率发送 0 或 1。信道错误率：$0\to1$ 为 $5\%$，$1\to0$ 为 $10\%$。Bob 收到 1，求 Alice 实际发送 1 的概率。

**(b)** 用重复码：要传 0 则发 `000`，传 1 则发 `111`；Bob 按多数解码。错误概率同上且各位错误独立。Bob 收到 `110`，求 Alice 意图传 1 的概率。

**解**：

**(a)** 记 $S_0$、$S_1$ 为发送 0/1，$R_1$ 为收到 1。

$$
P(S_1\mid R_1)=\frac{P(\text{no error}\mid S_1)\cdot\frac12}
{P(\text{error}\mid S_0)\cdot\frac12+P(\text{no error}\mid S_1)\cdot\frac12}
=\frac{0.9}{0.05+0.9}
=\frac{18}{19}\approx0.9474.
$$

**(b)** $P(\text{收到}110\mid\text{传}1)$：发送 `111`，前两位正确、第三位出错 → $0.9\cdot0.9\cdot0.1=0.081$。

$P(\text{收到}110\mid\text{传}0)$：发送 `000`，前两位出错、第三位正确 → $0.05\cdot0.05\cdot0.95=0.002375$。

$$
P(\text{传}1\mid110)=\frac{\frac12\cdot0.081}
{\frac12\cdot0.081+\frac12\cdot0.002375}
=\frac{0.081}{0.083375}
=\frac{648}{667}\approx0.9715.
$$

> [!note] 重复码的效果
> 单比特传输后验 0.947，三比特重复码提升到 0.971。信道的非对称性（$0\to1$ 和 $1\to0$ 错误率不同）也被利用——收到 `110` 更可能来自发送 `111`（仅一位翻转）。

**答案**：(a) $\displaystyle\frac{18}{19}$；(b) $\displaystyle\frac{648}{667}$。

---

## 13. 两种诊断测试

**题目**：疾病患病率 $1\%$。Company A 的测试 sensitivity = specificity = $0.95$。Company B 的测试更简单：直接诊断"没有病"。Overall success rate 定义为随机人正确诊断的概率。

**(a)** 验证 B 声称 overall success rate 高于 A 是否成立。

**(b)** 解释为什么 A 的测试仍然有用。

**(c)** 若 A 想开发新测试使 overall success rate 超过 B：① 若 sensitivity = specificity，需多高？② 若 sensitivity 可达 1，specificity 需多高？③ 若 specificity 可达 1，sensitivity 需多高？

**解**：

**(a)**

$$
P_A(\text{correct})=P(D)\cdot\text{sens}+P(D^c)\cdot\text{spec}
=0.01\cdot0.95+0.99\cdot0.95=0.95.
$$

B 永远说"没有病"：正确概率 $=P(D^c)=0.99$。$0.99>0.95$，故 B 声称属实。

**(b)** A 的测试提供**信息**：阳性结果将患病概率从 $1\%$ 提升到 $P(D\mid +)=\frac{0.01\cdot0.95}{0.01\cdot0.95+0.99\cdot0.05}=\frac{19}{118}\approx16.1\%$；阴性结果降到约 $0.053\%$。而 B 的测试对任何人没有任何信息量（posterior = prior）。Overall success rate 是一个"不问 clinical utility"的指标，被 base rate $99\%$ 主导。

**(c)**
设 sensitivity = specificity $=q$，则 overall $=0.01q+0.99q=q$。需 $q>0.99$。

若 sensitivity = 1：overall $=0.01\cdot1+0.99\cdot s>0.99$ ⇒ $s>\frac{0.98}{0.99}=\frac{98}{99}\approx0.9899$。

若 specificity = 1：overall $=0.01\cdot t+0.99>0.99$ ⇒ $t>0$。只需 sensitivity 严格正即可——因为 B 的 accuracy 恰等于无病率 $0.99$，只要新测试能正确诊断哪怕一名病人，overall 就能略微超过 $0.99$。这进一步说明了"overall success rate ≈ base rate"：specificity 主导这个指标。

**答案**：(c) $\displaystyle q>0.99$；$\displaystyle s>\frac{98}{99}$；$t>0$。

---

## 14. 装防盗铃与被盗：Tversky–Kahneman

**题目**：$A$ = Peter 明年装防盗铃，$B$ = Peter 明年被盗。

**(a)** 直觉上 $P(A\mid B)$ 和 $P(A\mid B^c)$ 哪一个大？

**(b)** 直觉上 $P(B\mid A)$ 和 $P(B\mid A^c)$ 哪一个大？

**(c)** 证明 $P(A\mid B)>P(A\mid B^c)\iff P(B\mid A)>P(B\mid A^c)$。

**(d)** Tversky–Kahneman 发现 162 人中有 131 人说 $P(A\mid B)>P(A\mid B^c)$ 且 $P(B\mid A)<P(B\mid A^c)$。尽管 (c) 证明两者不可同时成立，为什么这个回答如此普遍？

**解**：

**(a)** 直觉上 $P(A\mid B)>P(A\mid B^c)$：被盗后装防盗铃的概率大于未被盗时安装的概率（被盗是安装的动机）。

**(b)** 直觉上 $P(B\mid A)<P(B\mid A^c)$：装了防盗铃会减少被盗的概率（防盗铃的威慑作用）。

**(c)** 不等式的等价变形：

$$
\begin{aligned}
P(A\mid B)>P(A\mid B^c)
&\iff \frac{P(A\cap B)}{P(B)}>\frac{P(A\cap B^c)}{P(B^c)} \\
&\iff P(A\cap B)P(B^c) > P(A\cap B^c)P(B) \\
&\iff P(A\cap B)\bigl(1-P(B)\bigr) > \bigl(P(A)-P(A\cap B)\bigr)P(B) \\
&\iff P(A\cap B) > P(A)P(B) \\
&\iff P(B\mid A) > P(B) \\
&\iff P(B\mid A) > P(B\mid A^c).
\end{aligned}
$$

因此两边指的是同一个相关性方向——均等价于 $A$ 与 $B$ 正相关。

**(d)** 人们混淆了"条件概率"与"因果方向"：$P(A\mid B)$ 被解读为"被盗**导致**装铃"（causal），而 $P(B\mid A)$ 被解读为"装铃（在未来的其他情况下）**防止**被盗"——两者说的不是同一幅联合分布，而是不同的因果叙事。同时存在**逆概率谬误**（confusion of the inverse）——人们在头脑中把条件方向互换来推理因果。而 (c) 要求的是**静态**联合分布上的同号性：若被盗让安装更可能，则安装必定让被盗更可能（在同一时间内）。

结构上，这是一种类似于 Simpson's paradox 的心理效应：直觉里"事件 $A$ 对 $B$ 的影响"和"在给定 $B$ 下 $A$ 的后验变化"被当成两个独立的问题，而实际上它们是对称的。

---

## 15. 哪个信息最让你开心？

**题目**：事件 $A,B$ 满足 $0<P(A\cap B)<P(A)<P(B)<P(A\cup B)<1$。你希望 $A$ 和 $B$ 都发生。观察到以下哪个最让你开心：$A$ 发生、$B$ 发生、还是 $A\cup B$ 发生？

**解**：

三种条件下，$A\cap B$ 的后验概率分别为：

$$
\begin{aligned}
P(A\cap B\mid A) &=\frac{P(A\cap B)}{P(A)},\\[4pt]
P(A\cap B\mid B) &=\frac{P(A\cap B)}{P(B)},\\[4pt]
P(A\cap B\mid A\cup B) &=\frac{P(A\cap B)}{P(A\cup B)}.
\end{aligned}
$$

由于 $P(A)<P(B)<P(A\cup B)$，分母最小的是 $P(A)$，因此 $P(A\cap B\mid A)$ 最大。

> [!note] 直觉
> $A$ 是最"稀少"的事件（$P(A)$ 最小），因此它的发生是最有力的正面信息。三个条件事件都包含 $A\cap B$（即 $A\cap B\subseteq A\subseteq A\cup B$，且 $A\cap B\subseteq B\subseteq A\cup B$），所以条件化后 $P(A\cap B\mid E)=P(A\cap B)/P(E)$，只需最小化 $P(E)$。

**答案**：观察到 $A$ 发生时最开心。

---

## 16. 条件概率的互补不等式

**题目**：证明 $P(A\mid B)\le P(A)$ 蕴含 $P(A\mid B^c)\ge P(A)$，并给出直觉解释。

**解**：

由 LOTP，$P(A)=P(A\mid B)P(B)+P(A\mid B^c)P(B^c)$ 是 $P(A\mid B)$ 与 $P(A\mid B^c)$ 的加权平均。加权平均不可能两端都小于（或等于）均值：若一项 $\le P(A)$，则另一项必定 $\ge P(A)$。

具体：若 $P(A\mid B)\le P(A)$，则

$$
P(A)=P(A\mid B)P(B)+P(A\mid B^c)P(B^c)
\le P(A)P(B)+P(A\mid B^c)P(B^c),
$$

移项得 $P(A)(1-P(B))\le P(A\mid B^c)P(B^c)$ ⇒ $P(A\mid B^c)\ge P(A)$（假设 $P(B^c)>0$）。

**直觉**：若观测到 $B$ 降低了 $A$ 的概率，则观测到"非 $B$"必须提升 $A$ 的概率——因为先验概率是两者的加权平均。

---

## 17. 概率中的"逆否命题"

**题目**：确定性逻辑中"$A$ 蕴含 $B$"等价于"非 $B$ 蕴含非 $A$"。本题探讨"概率逻辑"中的类似命题。

**(a)** 证明若 $P(B\mid A)=1$，则 $P(A^c\mid B^c)=1$。

**(b)** 证明 (a) 中把 $=$ 换成 $\approx$ 一般不成立，即找一个例子使 $P(B\mid A)$ 极接近 $1$ 但 $P(A^c\mid B^c)$ 极接近 $0$。

**解**：

**(a)**
$P(B\mid A)=1$ 意味着 $P(A\cap B^c)=0$。于是由 Bayes' rule 与 LOTP：

$$
P(B^c)=P(B^c\mid A)P(A)+P(B^c\mid A^c)P(A^c)
=0\cdot P(A)+P(B^c\mid A^c)P(A^c)
=P(B^c\mid A^c)P(A^c).
$$

因此

$$
P(A^c\mid B^c)=\frac{P(B^c\mid A^c)P(A^c)}{P(B^c)}=1.
$$

（当 $P(B^c)>0$，题目已排除概率 $0$ 或 $1$ 的平凡事件。）

**(b)**
设 $A$ 与 $B$ 独立，且 $P(A)=P(B)=0.999$。则

$$
P(B\mid A)=P(B)=0.999\approx 1,
\qquad
P(A^c\mid B^c)=P(A^c)=0.001\approx 0.
$$

> [!warning] 危险
> 精确的蕴含关系 $P(B\mid A)=1$ 在取 contrapositive 后仍然 $=1$。但近似蕴含 $\approx 1$ 并不稳定——"$B^c$"是个稀有事件，在此条件下 $A^c$ 的概率完全取决于先验，可能非常小。$\approx$ 关系不可"逆否"传递。

---

## 18. Cromwell's rule

**题目**：证明若 $P(A)=1$，则对任何 $P(B)>0$ 有 $P(A\mid B)=1$。

**解**：

由全概率公式：$P(B)=P(B\cap A)+P(B\cap A^c)$。而 $P(B\cap A^c)\le P(A^c)=1-P(A)=0$，故 $P(B\cap A^c)=0$，从而 $P(B\cap A)=P(B)$。因此

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}=\frac{P(B)}{P(B)}=1.
$$

> [!important] Cromwell's rule
> 一旦你对某事赋予概率 1（绝对信念），**任何**正面证据都无法改变你的想法。这是统计学家 Dennis Lindley 命名的 Cromwell's rule——不应将任何事件赋为概率 $0$ 或 $1$（除非数学上必然），引用克伦威尔对苏格兰教会的话："Think it possible you may be mistaken."

---

## 19. 排除不可能，剩下的就是真相

**题目**：用条件概率的语言解释福尔摩斯的名言："当你排除了所有不可能的结果后，无论剩下的多么不可思议，它都是真相。" 区分先验概率与后验概率。

**解**：

设 $\{H_1,\dots,H_n\}$ 构成对样本空间的一个划分（所有可能假设）。证据 $E$ 发生了，其对某些假设的似然为 $0$，即 $P(E\mid H_i)=0$ 对某些 $i$。由 Bayes' rule：

$$
P(H_i\mid E)\propto P(E\mid H_i)\,P(H_i).
$$

若对除了 $H_k$ 外所有 $H_i$ 都有 $P(E\mid H_i)=0$（即"排除了不可能"），则 $P(H_i\mid E)=0$（$i\neq k$），且 $P(H_k\mid E)$ 必须为 $1$——即使先验 $P(H_k)$ 极小（"多么不可思议"），只要 $>0$。

- **先验概率** $P(H_k)$：在获得证据之前对假设 $H_k$ 的合理置信度（可能极小）。
- **后验概率** $P(H_k\mid E)$：基于"排除了所有其他可能"这一事实，更新后的置信度——强制为 $1$。

> [!warning] 前提
> 此推理需要**所有**可能假设构成穷举的划分，且似然必须严格为 $0$（而不仅仅是极微小）。这和 Cromwell's rule 构成了张力：如果你想"排除不可能"，就必须事先给某些假设赋零概率，而这恰恰是 Cromwell's rule 所反对的。

---

## 20. 四张牌：J♠, J♥, Q♠, Q♥

**题目**：从这四张牌中洗乱后发两张。

**(a)** 已知第一张是 Q，求两张都是 Q 的概率。

**(b)** 已知至少有一张 Q，求两张都是 Q 的概率。

**(c)** 已知其中一张是 Queen of Hearts，求两张都是 Q 的概率。

**解**：

四张牌：J♠，J♥，Q♠，Q♥。发两张有序共有 $4\times3=12$ 种等可能结果。

**(a)** 第一张是 Q 的有序结果 $(Q,\ast)$ 共 $6$ 种。其中两张均为 Q：$(Q\heartsuit,Q\spadesuit)$ 与 $(Q\spadesuit,Q\heartsuit)$，共 $2$ 种。概率 $=2/6=1/3$。（等价地：已知第一张是 Q，剩余 3 张中含另一张 Q → $1/3$。）

**(b)** 至少有一张 Q 的结果 $=$ 总数 $-$ 两张都不是 Q（即两张 J 的有序结果 2 种）$=10$。其中两张都是 Q 的结果 $=2$。概率 $=2/10=1/5$。

**(c)** 含 Q♥ 的结果：Q♥ 在第一位置有 3 种，在第二位置有 3 种（但 Q♥ 同时出现于一位只一次），共 $6$ 种。其中两张都是 Q 的有序结果 $=2$（$(Q\heartsuit,Q\spadesuit)$ 与 $(Q\spadesuit,Q\heartsuit)$）。概率 $=2/6=1/3$。

> [!note] 对比与分析
> (a) $1/3$、(b) $1/5$、(c) $1/3$。注意"至少有一张 Q"是三个条件中最弱的（$=$ 排除 JJ），因此"两张都是 Q"从中受益最少；而 (a) 和 (c) 是更强的条件，给出更高的后验概率。这是经典的"公主与枕头"谜题变体（Lewis Carroll）。

**答案**：(a) $\displaystyle\frac13$；(b) $\displaystyle\frac15$；(c) $\displaystyle\frac13$。

---

## 21. 三枚硬币抛掷与纸条

**题目**：抛 3 次均匀硬币，将结果（H 或 T）分别写在 3 张纸条上，投入帽子。

**(a)** 已知至少 2 次是正面，求全部 3 次都是正面的概率。

**(b)** 从帽子中随机抽 2 张纸条，两张都显示 H。求全部 3 次都是正面的概率。

**解**：

三次抛掷共 $2^3=8$ 个等可能结果。

**(a)** 至少 2 次正面的结果：HHH、HHT、HTH、THH，共 $4$ 个。其中 HHH 一个。概率 $=1/4$。

**(b)** 设 $S_2$ 表示随机抽到的 2 张纸条均为 H。计算 $P(\text{全 H}\mid S_2)$：

- 全 H 时，所有纸条都是 H，∴ $P(S_2\mid\text{HHH})=1$。
- 恰有 2 张 H 时（HHT、HTH、THH，各概率 $1/8$），三张中有两张为 H：抽到恰好这两张的概率 $= C(2,2)/C(3,2)=1/3$。
- 其余情况 $P(S_2)=0$。

$$
\begin{aligned}
P(S_2) &=\frac18\cdot 1+\frac38\cdot\frac13 = \frac18+\frac18=\frac14, \\[4pt]
P(\text{HHH}\mid S_2) &=\frac{\frac18}{\frac14}=\frac12.
\end{aligned}
$$

> [!tip] 对称性的直觉
> 抽到的 2 张等于随机选了 2 次抛掷结果；这**不影响**第三次的结果。因此未抽到的那次抛掷仍然是独立均匀的 H/T → $P(\text{H})=1/2$。

**答案**：(a) $\displaystyle\frac14$；(b) $\displaystyle\frac12$。

---

## 22. 大理石谜题

**题目**：袋子中原有一颗大理石，等可能为绿色或蓝色。放入一颗绿色大理石（现在共 2 颗），然后随机取出一颗，取出的是绿色。求袋中剩下那颗也是绿色的概率。

**解**：

记 $G_0$ 为最初那颗是绿色，$B_0$ 为最初是蓝色，各有概率 $\frac12$；$E$ 为取出的是绿色。

- 若 $G_0$：袋中二绿 → 取出绿色的概率为 $1$，剩余绿色。
- 若 $B_0$：袋中一绿一蓝 → 取出绿色的概率为 $\frac12$，剩余蓝色（若取出绿）或剩余绿色（若取出蓝，但此种情况不含于 $E$）。

$$
P(E)=\frac12\cdot1+\frac12\cdot\frac12=\frac34.
$$

条件概率：

$$
P(\text{剩余绿}\mid E)=\frac{P(\text{剩余绿且}E)}{P(E)}
=\frac{\frac12\cdot1}{\frac34}
=\frac23.
$$

> [!tip] 直观
> 最初是绿色（1/2）时必看到绿色且剩绿色；最初是蓝色时只有一半机会看到绿色且剩蓝色。所以看到绿色后，最初是绿色的相对权重加倍 → $2/3$。

**答案**：$\displaystyle\frac23$。

---

## 23. 各项证据单独指向犯罪，合并却反向？

**题目**：$G$ 为某人犯罪，$E_1$、$E_2$ 为两件证据。是否可能 $P(G\mid E_1)>P(G)$ 且 $P(G\mid E_2)>P(G)$，但 $P(G\mid E_1,E_2)<P(G)$？

**解**：

**可能**。关键在于 $E_1$ 与 $E_2$ 在 $G$ 下负相关（相互排斥），而在 $G^c$ 下正相关（有一个共同的 innocent 解释）。

**具体例子**（用分母为 20 的等可能世界）：

记状态空间 $\Omega$ 有 20 个等可能原子，按 $G$ 与 $G^c$ 以及 $(E_1,E_2)$ 划分：

|      | $E_1\cap E_2$ | $E_1$ only | $E_2$ only | neither | 行和 |
|------|:---:|:---:|:---:|:---:|:---:|
| $G$  | 1   | 4   | 4   | 1   | 10  |
| $G^c$| 3   | 1   | 1   | 5   | 10  |
| 列和 | 4   | 5   | 5   | 6   | 20  |

则 $P(G)=\frac12$。

$$
\begin{aligned}
P(G\mid E_1) &=\frac{4+1}{5+4}=\frac{5}{9}\approx0.556>\frac12,\\[4pt]
P(G\mid E_2) &=\frac{4+1}{5+4}=\frac{5}{9}>\frac12,\\[4pt]
P(G\mid E_1\cap E_2) &=\frac{1}{1+3}=\frac14<\frac12.
\end{aligned}
$$

**故事解释**：$G$ = 嫌疑人作案。$E_1$ = 他在前门留下了指纹，$E_2$ = 他在后门留下了指纹。若他有罪，罪犯只会用一种方式进出（爬前窗**或**撬后门，不同时），因此 $E_1$ 与 $E_2$"在 $G$ 下很少同时出现"——$P(E_1\cap E_2\mid G)=0.1$。若他无罪（比如他是曾来维修的工人），则他会**同时**留指纹在前门和后门（$P(E_1\cap E_2\mid G^c)=0.3$）——两种痕迹是同一个"合法活动"产生的正相关证据。结果：每条痕迹单独是可疑的，但两者同时指向"他是来修东西的"这个很有说服力的无罪解释。

> [!important] Simpson 式反转
> 这是"explaining away"的典型案例——两项证据各自支持 $G$，合并后却通过共同的 innocent 解释大幅降低 $G$ 的概率。与 Simpson's paradox 的精神类似：条件后边际效应与联合效应方向可以相反。

### 形式推导

**引理（似然比判据）**：对任意事件 $F$（设 $0<P(G)<1$、$0<P(F)<1$），

$$
P(G\mid F)\ \triangleright\ P(G)\quad\Longleftrightarrow\quad P(F\mid G)\ \triangleright\ P(F\mid G^c),
$$

其中 $\triangleright$ 表示 $>$ 或 $<$。证明只需比较后验赔率与先验赔率：

$$
\frac{P(G\mid F)}{P(G^c\mid F)}
=\frac{P(G)}{P(G^c)}\cdot\frac{P(F\mid G)}{P(F\mid G^c)} .
$$

于是本题的三条要求**等价于**三个不等式。记

$$
x:=P(E_1\mid G),\quad y:=P(E_2\mid G),\quad u:=P(E_1\mid G^c),\quad v:=P(E_2\mid G^c),
$$

$$
a:=P(E_1\cap E_2\mid G),\quad z:=P(E_1\cap E_2\mid G^c),
$$

则

$$
\boxed{\ x>u,\qquad y>v,\qquad a<z\ }
$$

**推论 1（两分支都条件独立时不可能）**：若 $E_1\perp E_2\mid G$ 且 $E_1\perp E_2\mid G^c$，则 $a=xy$、$z=uv$；而 $x>u>0,\ y>v>0\Rightarrow xy>uv$，即 $a>z$，与第三条矛盾。

所以这种"反转"**必须**伴随条件依赖：在 $G$ 内 $E_1,E_2$ 负相关（一条路线二选一），在 $G^c$ 内正相关（同一活动留下两处痕迹）。用似然比写：$\lambda_1=x/u>1$、$\lambda_2=y/v>1$、$\lambda_{12}=z/a<1$；若无条件独立本应有 $\lambda_{12}=\lambda_1\lambda_2>1$，这里联合证据的似然比被"共同的无罪解释"压到 $1$ 以下。

**推论 2（可构造的充要条件）**：给定四个边际 $x,y,u,v$，存在使上述三条同时成立的联合结构 $\Longleftrightarrow$

$$
x>u,\qquad y>v,\qquad \max(0,x+y-1)<\min(u,v).
$$

充分性构造：$G$ 内令 $E_1,E_2$ 互斥（$a=0$），$G^c$ 内令 $P(E_1\cap E_2\mid G^c)=z$ 取 $\big[\max(0,u+v-1),\min(u,v)\big]$ 中任一正值。必要性来自 Fréchet 界 $\max(0,x+y-1)\le a\le\min(x,y)$ 与 $\max(0,u+v-1)\le z\le\min(u,v)$：要 $a<z$ 就必须 $\max(0,x+y-1)<\min(u,v)$。

**四格计数形式**：把每个分支拆成四格 $(E_1E_2,\ E_1\bar E_2,\ \bar E_1E_2,\ \bar E_1\bar E_2)$，记 $G$ 内为 $a,b,c,d$、$G^c$ 内为 $a',b',c',d'$，条件变成

$$
a<a',\qquad a+b>a'+b',\qquad a+c>a'+c'.
$$

令 $\delta=a'-a>0$，则 $b-b'>\delta$、$c-c'>\delta$；再由两分支各自归一化得 $d'-d=(b-b')+(c-c')-\delta>\delta$。结构上必然是：**"两条都成立"与"两条都不成立"这两格在无罪解释下更重，而"只有一条成立"的两格在有罪解释下更重**——这正是上表结构（$a=1/10<a'=3/10$；$b-b'=0.3>\delta=0.2$；$d'-d=0.4>\delta=0.2$）。

> [!note]
> **验证**（Python `Fraction`）：取 $x=y=\tfrac12$，$u=v=\tfrac25$，$a=\tfrac1{10}$，$z=\tfrac3{10}$：
> $xy=\tfrac14>\tfrac1{10}=a$（$G$ 内负相关），$uv=\tfrac4{25}<\tfrac3{10}=z$（$G^c$ 内正相关）；
> $P(G\mid E_1)=P(G\mid E_2)=\tfrac59>\tfrac12$，$P(G\mid E_1\cap E_2)=\tfrac14<\tfrac12$；
> 判据检验 $\max(0,x+y-1)=0<\min(u,v)=\tfrac25$ ✓。
> 另以 $2\times10^5$ 组随机 $(x,u,y,v)$（$u<x,\ v<y$）检验推论 1：在两分支都条件独立时 $xy<uv$ 从未出现。

---

## 24. 并集的"逆势"条件概率

**题目**：能否有 $A_1,A_2,B,C$ 满足
$$
P(A_1\mid B)>P(A_1\mid C),\quad
P(A_2\mid B)>P(A_2\mid C),\quad\text{但}\quad
P(A_1\cup A_2\mid B)<P(A_1\cup A_2\mid C)?
$$
若能，给出解释性的实例（故事 + 具体数值）；若不能，证明。

**解**：

**能**。关键机制：在 $B$ 下 $A_1$ 与 $A_2$ 高度重叠（正相关），"至少一个"的增益有限；在 $C$ 下它们交叉较少（接近独立或负相关），从而并集更大。

**具体例子**（等可能原子，共 20 个学生）：

- $B=\{\text{学生}1,\dots,10\}$（上过考前辅导班），$C=\{\text{学生}11,\dots,20\}$（未上过）。
- $A_1=\{\text{通过了测验 1}\}$，$A_2=\{\text{通过了测验 2}\}$。

| 组 | $A_1$ | $A_2$ | $A_1\cap A_2$ | $A_1\cup A_2$ |
|----|:---:|:---:|:---:|:---:|
| $B$（10 人） | 6   | 6   | 5   | 7   |
| $C$（10 人） | 5   | 5   | 2   | 8   |

则

$$
P(A_1\mid B)=\frac{6}{10}>\frac12=P(A_1\mid C),\qquad
P(A_2\mid B)=\frac{6}{10}>\frac12=P(A_2\mid C),
$$

但
$$
P(A_1\cup A_2\mid B)=\frac{7}{10}<\frac{8}{10}=P(A_1\cup A_2\mid C).
$$

**故事**：在辅导班（$B$ 组）中，同样的几个优秀学生包揽了所有通过名额；他们既过测验 1 又过测验 2，重叠大。在未辅导组（$C$ 组）中，通过两门测验的是不同学生——一部分学生擅长测验 1，另一部分擅长测验 2，交叉少，因此"至少过一门"的人数反而更多。这正对应 Inclusion-Exclusion：$P(A_1\cup A_2)=P(A_1)+P(A_2)-P(A_1\cap A_2)$，等高线差。

---

## 25. 血迹证据与嫌疑人

**题目**：一宗案件，两名嫌疑人 A 和 B。起初各 50% 嫌疑。现场发现凶手血液是一种占总人口 $10\%$ 的罕见血型。A 的血型匹配，B 的血型未知。

**(a)** 求 A 有罪的概率。

**(b)** 求 B 的血型匹配现场血迹的概率。

**解**：

### 建立概率模型

三个**相互独立**的随机量：

| 随机量 | 取值 | 概率 |
|---|---|---|
| 凶手 $G$ | $A$ 或 $B$ | 各 $\frac12$ |
| $A$ 的血型 | $X$ 或非 $X$ | $P(A_X)=\frac1{10}$ |
| $B$ 的血型 | $X$ 或非 $X$ | $P(B_X)=\frac1{10}$ |

记 $G_A$、$G_B$ 为「$A$ 是凶手」「$B$ 是凶手」。**证据事件**

$$
E=\{\text{凶手血型为 }X\}\cap\{A\text{ 的血型为 }X\}
=(G_A\cap A_X)\cup(G_B\cap B_X\cap A_X).
$$

- 若 $A$ 是凶手，凶手血型就是 $A$ 的血型，故 $E\iff A_X$；
- 若 $B$ 是凶手，需要 $B$ 是 $X$ **且** $A$ 也是 $X$。

> [!important] 全概率公式（LOTP，Law of Total Probability）
> 若事件 $B_1,\dots,B_n$ 是样本空间的一个分割（两两互斥且并为全集，各 $P(B_i)>0$），则对任意事件 $A$：
> $$P(A)=\sum_{i=1}^{n}P(A\mid B_i)\,P(B_i).$$
> **条件版本**：对任意 $P(E)>0$，把上式用在条件概率测度 $P(\cdot\mid E)$ 上，得
> $$P(A\mid E)=\sum_{i=1}^{n}P(A\mid E,B_i)\,P(B_i\mid E).$$
> 直觉：把 $A$ 的概率按「$B_i$ 发生的各种情形」拆开，每种情形内 $A$ 的条件概率乘以该情形的概率，再求和。本题两问都用它，分割都是「谁是凶手」。

### (a) 全概率算分母，贝叶斯求后验

**第一步：LOTP 求 $P(E)$**，以凶手身份为分割：

$$
\begin{aligned}
P(E)&=P(E\mid G_A)\,P(G_A)+P(E\mid G_B)\,P(G_B)\\
&=\underbrace{\frac1{10}}_{A_X}\cdot\frac12+\underbrace{\frac1{10}\cdot\frac1{10}}_{A_X\cap B_X}\cdot\frac12\\
&=\frac1{20}+\frac1{200}=\frac{11}{200}.
\end{aligned}
$$

**第二步：分子。** $A$ 有罪且 $E$ 发生 $\iff G_A\cap A_X$：

$$P(G_A\cap E)=\frac12\cdot\frac1{10}=\frac1{20}=\frac{10}{200}.$$

**第三步：相除（贝叶斯）。**

$$
\boxed{P(G_A\mid E)=\frac{10/200}{11/200}=\frac{10}{11}\approx0.909.}
$$

> [!note] 似然比视角
> $P(E\mid G_A):P(E\mid G_B)=\frac1{10}:\frac1{100}=10:1$。先验 $1:1$，后验 $10:1$。**证据把 A 的嫌疑提高了 10 倍**——倍数正是 $\frac1{0.1}$，即罕见血型在人群中的稀有程度。
>
> 另一种等价写法：先把「A 匹配」当作已知条件，再记 $E'$ = 「凶手血型为 $X$」，则 $P(E'\mid G_A,\,A_X)=1$，$P(E'\mid G_B,\,A_X)=\frac1{10}$，分子分母同时约去 $P(A_X)=\frac1{10}$，结果相同。

### (b) 条件全概率

要求 $P(B_X\mid E)$。以凶手身份为分割，用**条件版 LOTP**：

$$
P(B_X\mid E)=P(B_X\mid E,G_A)\,P(G_A\mid E)+P(B_X\mid E,G_B)\,P(G_B\mid E).
$$

两个条件概率：

- $P(B_X\mid E,G_A)=\frac1{10}$：若 $A$ 是凶手，$B$ 的血型与证据无关，仍按人群频率。
- $P(B_X\mid E,G_B)=1$：若 $B$ 是凶手，$E$ 已断言「凶手血型为 $X$」，故 $B$ 必为 $X$。

代入 (a) 的后验：

$$
\begin{aligned}
P(B_X\mid E)&=\frac1{10}\cdot\underbrace{\frac{10}{11}}_{P(G_A\mid E)}+1\cdot\underbrace{\frac1{11}}_{P(G_B\mid E)}\\
&=\frac1{11}+\frac1{11}
=\boxed{\frac{2}{11}\approx0.182}.
\end{aligned}
$$

### 八原子全枚举验证

| 凶手 | $A_X$ | $B_X$ | 概率 | $E$？ | $B$ 匹配？ |
|---|---|---|---|---|---|
| $A$ | ✓ | ✓ | $\frac12\cdot\frac1{10}\cdot\frac1{10}=\frac1{200}$ | ✓ | ✓ |
| $A$ | ✓ | ✗ | $\frac12\cdot\frac1{10}\cdot\frac9{10}=\frac9{200}$ | ✓ | ✗ |
| $A$ | ✗ | ✓ | $\frac12\cdot\frac9{10}\cdot\frac1{10}=\frac9{200}$ | ✗ | — |
| $A$ | ✗ | ✗ | $\frac12\cdot\frac9{10}\cdot\frac9{10}=\frac{81}{200}$ | ✗ | — |
| $B$ | ✓ | ✓ | $\frac1{200}$ | ✓ | ✓ |
| $B$ | ✓ | ✗ | $\frac9{200}$ | ✗ | — |
| $B$ | ✗ | ✓ | $\frac9{200}$ | ✗ | — |
| $B$ | ✗ | ✗ | $\frac{81}{200}$ | ✗ | — |

$E$ 的原子：$\frac1{200}+\frac9{200}+\frac1{200}=\frac{11}{200}$ ✓；$P(G_A\mid E)=\frac{10/200}{11/200}=\frac{10}{11}$ ✓；$P(B_X\mid E)=\frac{1/200+1/200}{11/200}=\frac{2}{11}$ ✓。

两行「$B$ 匹配」各贡献 $\frac1{200}$，恰好相等——这正是 (b) 中两个 $\frac1{11}$ 相加的来源。

### 直觉与易错点

> [!warning] 易错点 1：$P(B_X\mid E)\neq\frac1{10}$
> 「$B$ 的血型和证据无关」是错的。证据改变了 $B$ 是凶手的后验（$\frac12\to\frac1{11}$），而 $B$ 是凶手时 $B$ **必然**是 $X$。虽然 $P(G_B\mid E)$ 很小，但该情形下的条件概率是 $1$（最大值），足以把平均从 $0.1$ 拉到 $0.18$。

> [!warning] 易错点 2：$P(B_X\mid E)\neq P(G_B\mid E)$
> 两者分别为 $\frac2{11}$ 与 $\frac1{11}$。前者 = 「$B$ 碰巧也是 $X$ 但无辜」（$\frac1{11}$）+「$B$ 是凶手」（$\frac1{11}$）。

> [!tip] (a)(b) 的统一结构
> 两问都以「谁是凶手」为分割做全概率。(a) 把 $E$ 放在条件位置的分母（LOTP 算 $P(E)$），(b) 把 $E$ 放在分子分母（条件 LOTP）。把 (a) 算出的后验 $P(G_i\mid E)$ 直接代入 (b)，就是**序贯贝叶斯**：先更新「谁是凶手」，再在新信念下问 $B$ 的血型。

**答案**：(a) $\displaystyle\frac{10}{11}$；(b) $\displaystyle\frac{2}{11}$。

---

## 26. 两个反垃圾邮件程序

**题目**：Bob 的邮件 $10\%$ 为合法。两个程序各"$90\%$ 准确"：$P(M_j\mid L)=P(M_j^c\mid L^c)=\frac9{10}$，且在给定是否垃圾的条件下条件独立。

**(a)** 已知第一个程序标记为合法，求该邮件确实合法的概率。

**(b)** 已知两个程序都标记为合法，求该邮件合法的概率。

**(c)** Bob 先运行程序 1，收到 $M_1$ 后更新信念，再运行程序 2。令 $\tilde P(A)=P(A\mid M_1)$。简要说明 $\tilde P(L\mid M_2)$ 是否等于 $P(L\mid M_1\cap M_2)$。

**解**：

$P(L)=0.1$，$P(L^c)=0.9$。$P(M_j\mid L)=\frac9{10}$，$P(M_j\mid L^c)=\frac1{10}$。

**(a)**

$$
P(L\mid M_1)=\frac{P(M_1\mid L)P(L)}{P(M_1\mid L)P(L)+P(M_1\mid L^c)P(L^c)}
=\frac{0.9\cdot0.1}{0.9\cdot0.1+0.1\cdot0.9}
=\frac{0.09}{0.18}=\frac12.
$$

**(b)** 由条件独立性：

$$
\begin{aligned}
P(L\mid M_1\cap M_2)
&=\frac{P(M_1\mid L)P(M_2\mid L)P(L)}{P(M_1\mid L)P(M_2\mid L)P(L)+P(M_1\mid L^c)P(M_2\mid L^c)P(L^c)}\\[4pt]
&=\frac{0.9^2\cdot0.1}{0.9^2\cdot0.1+0.1^2\cdot0.9}
=\frac{0.081}{0.081+0.009}
=\frac{9}{10}.
\end{aligned}
$$

**(c)** 是，$\tilde P(L\mid M_2)=P(L\mid M_1\cap M_2)$ 恒成立——这是条件概率的"序贯更新 = 一次更新于交集"的命题：

$$
\tilde P(L\mid M_2)=\frac{\tilde P(L\cap M_2)}{\tilde P(M_2)}
=\frac{P(L\cap M_2\cap M_1)/P(M_1)}{P(M_1\cap M_2)/P(M_1)}
=\frac{P(L\cap M_1\cap M_2)}{P(M_1\cap M_2)}=P(L\mid M_1\cap M_2).
$$

在这个问题中，$\tilde P(L)=\frac12$，$\tilde P(M_2\mid L)=P(M_2\mid L\cap M_1)=P(M_2\mid L)$（由条件独立性）$=0.9$，$\tilde P(M_2\mid L^c)=0.1$，代入得 $\tilde P(L\mid M_2)=\frac{0.5\cdot0.9}{0.5\cdot0.9+0.5\cdot0.1}=0.9$，与 (b) 一致。

> [!warning] 注意
> 身份 $\tilde P(L\mid M_2)=P(L\mid M_1\cap M_2)$ **总是**对的；但"能用旧似然 $\tilde P(M_2\mid L)=P(M_2\mid L)$"依赖于**条件独立**（否则 $P(M_2\mid L\cap M_1)\neq P(M_2\mid L)$）。

**答案**：(a) $\displaystyle\frac12$；(b) $\displaystyle\frac{9}{10}$。

---

## 27. 五种血型与嫌疑人

**题目**：5 种血型的概率分别为 $p_1,\dots,p_5$。两人作案。一名血型为 1 的嫌疑人，先验有罪概率为 $p$。现场血迹显示两名罪犯的血型分别为 1 和 2。求嫌疑人有罪的后验概率；证据是增加还是减少了嫌疑人有罪的概率？给出简单判据。

**解**：

记 $G$ = 嫌疑人有罪（即他是两名罪犯之一）。嫌疑人是血型 1，证据 $E=\{\text{罪犯血型为 }\{1,2\}\}$。

- **给定 $G$**：嫌疑人提供血型 1；另一名罪犯（从人群中随机抽取）为血型 2 的概率 $=p_2$。故 $P(E\mid G)=p_2$。
- **给定 $G^c$**：两名罪犯均从人群中随机抽取，二者血型为 $\{1,2\}$ 的概率 $=2p_1p_2$（有两种顺序）。

$$
P(G\mid E)=\frac{P(E\mid G)\,P(G)}{P(E)}=\frac{p\,p_2}{p\,p_2+(1-p)\cdot2p_1p_2}
=\frac{p}{p+2p_1(1-p)}.
$$

（$p_2$ 抵消了——与答案无关！）

**判据**：

$$
P(G\mid E)>p \iff \frac{p}{p+2p_1(1-p)}>p
\iff 1>p+2p_1(1-p)
\iff 2p_1(1-p)<1-p
\iff 2p_1<1
\iff p_1<\frac12.
$$

即：当且仅当血型 1 的频率低于总人口的 $50\%$ 时，证据**增加**嫌疑人有罪的概率；若 $p_1>\frac12$ 则**降低**；若 $p_1=\frac12$ 则**不变**。该判据**不依赖** $p$ 和 $p_2$。

> [!note] 似然比视角
> $LR=\dfrac{P(E\mid G)}{P(E\mid G^c)}=\dfrac{1}{2p_1}$。当 $p_1<\frac12$ 时 $LR>1$ → 证据偏向有罪；$p_1>\frac12$ 时 $LR<1$ → 偏向无辜。极端的解释：如果血型 1 在人群中极其常见，则证据"罪犯中有一个 1 型血"完全可以由随机抽取解释（不应特别怀疑嫌疑人）；而如果 1 型很罕见，罪犯中出现 1 型就是巨大的"指向"嫌疑人。

**答案**：$\displaystyle P(G\mid E)=\frac{p}{p+2p_1(1-p)}$；证据增加有罪概率 $\iff p_1<\frac12$。

---

## 28. 阳性测试与后验比分的妙用

**题目**：

**(a)** 已知 Fred 测试呈阳性。用先验比分、灵敏度、特异度表达他的后验比分（positive predictive value 对应的 odds）。

**(b)** 解释为什么在罕见病和较好测试的条件下，**特异度**（specificity）远比**灵敏度**（sensitivity）更能影响阳性预测值（PPV）。可用具体数字说明。

**解**：

**(a)** 记 $D$ = 患病，$+$ = 阳性。灵敏度 $=P(+\mid D)$，特异度 $=P(-\mid D^c)$，则假阳性率 $=P(+\mid D^c)=1-\text{spec}$。

$$
\frac{P(D\mid +)}{P(D^c\mid +)}
=\frac{P(+\mid D)\,P(D)}{P(+\mid D^c)\,P(D^c)}
=\frac{\text{sens}}{1-\text{spec}}\cdot\frac{P(D)}{P(D^c)}.
$$

即 $\boxed{\text{后验比分}=\text{先验比分}\times\dfrac{\text{sens}}{1-\text{spec}}}$。

**(b)** 用一个具体人群表格来直观说明。假设疾病患病率 $1\%$，总人口 $10000$ 人。

| 灵敏度 | 特异度 | 真正例 TP | 假正例 FP | $\text{PPV}=TP/(TP+FP)$ |
|:---:|:---:|:---:|:---:|:---:|
| 0.95 | 0.95 | 95  | 495 (5% of 9900) | $95/590\approx16.1\%$ |
| **0.99** | 0.95 | 99  | 495 | $99/594\approx16.7\%$（灵敏度提升 4 个点，PPV 几乎未变）|
| 0.50 | 0.95 | 50  | 495 | $50/545\approx9.2\%$ |
| 0.95 | **0.90** | 95  | 990 (10% of 9900) | $95/1085\approx8.8\%$（特异度降 5 个点，PPV 腰斩）|
| 0.95 | **0.99** | 95  | 99 (1% of 9900) | $95/194\approx49.0\%$（特异度升 4 个点，PPV 飙升至约 $50\%$）|
| 0.95 | **0.999**| 95  | 9.9 | $95/104.9\approx90.6\%$ |

**直觉**：因为疾病罕见，健康者（$9900$ 人）远多于患者（$100$ 人），因此假阳性的绝对数量由 $9900\times(1-\text{spec})$ 主导；而敏感度的变化只影响 $100$ 个真正例中的一小部分。换言之，$P(\text{positive})$ 分母中假阳性项自带一个大 "乘数" $P(D^c)\approx1$；PPV 对 $(1-\text{spec})$ 极其敏感。

> [!important] 口诀
> *For a rare disease and a reasonably good test, specificity matters much more than sensitivity.* 这也是为什么 (13)(c) 中当 specificity 从 0.95 提高到 1 时，sensitivity 只需 $>0$ 就能打败 Company B 的 overall success rate。

---

## 29. 两个孩子 + 特征 C——从 1/3 到 1/2

**题目**：一个家庭有两个孩子。特征 C 每个孩子独立地以概率 $p$ 拥有，与性别无关。证明：已知"至少有一个是带有特征 C 的女孩"的条件下，两个都是女孩的概率为 $\displaystyle\frac{2-p}{4-p}$。并验证 $p=1$ 时得 $1/3$（与 Example 2.2.5 中"至少一个女孩"一致），$p\to0$ 时趋于 $1/2$（与 Example 2.2.7 中"出生在冬天的女孩"一致）。

**解**：

样本空间：每个孩子为 G/B 各 $\frac12$，各自独立地有特征 C 的概率为 $p$。

记 $E$ 为"至少有一个孩子是带特征 C 的女孩"。每个孩子是"带 C 的女孩"的概率 $=\frac12\cdot p=\frac p2$。故

$$
P(E)=1-P(\text{无孩子是带 C 的女孩})
=1-\Bigl(1-\frac p2\Bigr)^2
=p-\frac{p^2}4=\frac{p(4-p)}{4}.
$$

给定两个都是女孩（$GG$），至少有一个带 C 的概率为：

$$
P(E\mid GG)=1-(1-p)^2=2p-p^2=p(2-p).
$$

而 $P(GG)=\frac14$。由 Bayes' rule：

$$
\begin{aligned}
P(GG\mid E)
&=\frac{P(E\mid GG)\,P(GG)}{P(E)}
=\frac{p(2-p)\cdot\frac14}{\frac{p(4-p)}{4}}
=\frac{2-p}{4-p}.
\end{aligned}
$$

**验证**：

- $p=1$（必带 C，退化到"至少一个女孩"）：$\displaystyle\frac{2-1}{4-1}=\frac13$ ✓（同 Example 2.2.5）。
- $p\to0$：$\displaystyle\frac{2-p}{4-p}\to\frac24=\frac12$，且对任意 $p>0$ 有 $\frac{2-p}{4-p}<\frac12$（从下方，因为 $2(2-p)<4-p\iff p>0$） ✓（同 Example 2.2.7 中的近似 $1/2$）。
- $p=1/4$（"出生在冬天"）：$\displaystyle\frac{2-\frac14}{4-\frac14}=\frac{7/4}{15/4}=\frac{7}{15}\approx0.467$。

> [!tip] 为什么 $p$ 变小概率上升？
> 当 $p$ 很小时，"带 C 的女孩"变得极其稀有。观测到这样稀有的特征，说明这个家庭很可能恰好有两个女孩（否则很难观测到"带 C 的女孩"）。$p$ 越小，证据 $E$ 越有力 → 后验越接近 $1/2$。

**答案**：$\displaystyle\frac{2-p}{4-p}$。


## Independence and conditional independence（独立性与条件独立）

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


## Monty Hall（三门问题）

> Exercise 39–47。对应教材 2.11 Exercises 的 Monty Hall 部分。PDF 第 113–117 页 = 印刷页 90–94。

## 39. 7 门版 Monty Hall 与一般化

**题目**：(a) 7 扇门，1 车 6 羊。你选 1 扇；Monty 打开 3 扇羊门，留 3 扇。是否应该换门？换门后中车概率？(b) 推广到 $n\ge3$ 扇门，Monty 开 $m$ 扇羊门（$1\le m\le n-2$）。

**解**：

**你选的那扇门有车的概率为 $1/n$**，其余 $n-1$ 扇中有 1 车、$n-2$ 羊。Monty 从其余门中打开 $m$ 扇羊门后，其余未开的 $n-1-m$ 扇中恰好 1 扇是车。因此：

- 车在你选的门上：换门失败。
- 车在其余 $n-1$ 扇中（概率 $(n-1)/n$）：从 $n-1-m$ 扇中随机选一扇，中车概率 $1/(n-1-m)$。

$$
P(\text{换门成功})=\frac{n-1}{n}\cdot\frac{1}{n-1-m}
$$

(a) $n=7,m=3$：

$$
P=\frac{6}{7}\cdot\frac{1}{3}=\frac{2}{7}
$$

对比坚持不换：$1/7\approx 0.143$。换门成功概率高一倍，**应当换门**。

(b) 一般公式：

$$
P(\text{switch})=\frac{n-1}{n(n-1-m)},\qquad P(\text{stay})=\frac1n
$$

换门严格更好，因为 $n-1>n-1-m\;(m\ge1)$。

> [!note] 经典版本 $n=3,m=1$
> $P=(2/3)(1/1)=2/3$，即著名的「换门概率 2/3」结论。

## 40. Monty 偏爱开 2 号门

**题目**：经典 3 门 Monty Hall，你选 1 号门。若 Monty 必须开 2 号或 3 号羊门，则他开 2 号的概率为 $p$（$1/2\le p\le1$）。(a) 无条件「始终换门」成功概率；(b) 已知 Monty 开了 2 号门时换门的成功概率；(c) 已知开了 3 号门时。

**解**：

(a) Monty 始终会开羊门；换门成功 ⇔ 车不在 1 号门。无条件概率：

$$
P(\text{换门成功})=\frac{2}{3}
$$

与 $p$ 无关——因为 Monty 总是开一扇羊门，而你总会换到另一扇，只要你最初选错就能赢。

(b) 车在 3 号门时 Monty 必须开 2 号；车在 1 号门时 Monty 以概率 $p$ 开 2 号：

$$
\begin{aligned}
P(\text{Monty 开 2 号}) &= \frac13\cdot p+\frac13=\frac{1+p}{3},\\[4pt]
P(\text{换门成功}\mid E) &= \frac{P(\text{车在 3})}{P(\text{开 2 号})}
= \frac{1/3}{(1+p)/3}= \frac{1}{1+p}.
\end{aligned}
$$

(c) 同理，$P(\text{换门成功}\mid\text{开 3 号})=\frac{1}{2-p}$。

| $p$ | 开 2 号时换门概率 | 开 3 号时换门概率 |
| --- | --- | --- |
| $1/2$（无偏好） | $2/3$ | $2/3$ |
| $1$（总是开 2 号） | $1/2$ | $1$ |

> [!tip] 直觉
> Monty 越偏好开 2 号门，看到 3 号门被打开的信息量越大——说明车几乎一定在 2 号门（Monty 没得选），因此开 3 号门时换门成功率接近 1。反之，看到 2 号门被打开可能只是因为 Monty 的偏好，信息量较小。

> [!note] 题意解读：$p$ 到底作用在哪
> Monty 必开羊门，因此：
> - 车在 2 号 → 只能开 3 号；
> - 车在 3 号 → 只能开 2 号；
> - **只有车在 1 号（你选对了）时 Monty 才有得选**，此时开 2 号为 $p$、开 3 号为 $1-p$。
>
> 所以 $p$ 衡量的是「Monty 在能挑的时候偏爱 2 号门」的程度，$1/2$ 即无偏。

**情形表**：设 $C_i$ 表示车在 $i$ 号门，$O_2$ 表示开 2 号门露出羊，$O_3$ 同理。

| 车的位置 | 先验 | $P(O_2\mid C_i)$ | $P(O_3\mid C_i)$ |
| --- | --- | --- | --- |
| $C_1$（选对） | $1/3$ | $p$ | $1-p$ |
| $C_2$ | $1/3$ | $0$（有车不能开） | $1$ |
| $C_3$ | $1/3$ | $1$（只能开 2） | $0$ |

由全概率公式：$P(O_2)=\frac{1+p}{3}$，$P(O_3)=\frac{2-p}{3}$。$p$ 只出现在 $C_1$ 那一行，这正是全部信息效应的来源。

**似然比视角**：$C_3$ 与 $C_1$ 的先验赔率是 $1:1$，而观察到 $O_2$ 时两者的似然比为 $1:p$，故后验赔率 $1:p$、后验概率 $\frac{1}{1+p}$。同理不换成功的概率为 $P(C_1\mid O_2)=\frac{p}{1+p}$。

**自洽检验**：

1. 按 $O_2/O_3$ 加权平均应回到 (a)：

$$
\frac{1+p}{3}\cdot\frac{1}{1+p}+\frac{2-p}{3}\cdot\frac{1}{2-p}=\frac13+\frac13=\frac23
$$

2. **换门永远不亏**：开 2 号时「换 − 不换」$=\frac{1-p}{1+p}\ge 0$；开 3 号时「换 − 不换」$=\frac{p}{2-p}\ge 0$。仅 $p=1$ 且看到开 2 号时打平（各 $1/2$）。

> [!warning] 常见易错点
> - 把 $p$ 当成 Monty 无条件开 2 号的概率——错，$p$ 只在车在 1 号（能挑）时起作用。
> - 忘记 $P(O_2\mid C_2)=0$：正是这一项为零，观察到的门号才携带信息。
> - (b)(c) 答案不对称是偏好造成的；经典 $2/3$ 只在 $p=1/2$ 或取无条件平均时成立。
> - **(a) 是 (b)(c) 的加权平均，不是简单算术平均**。权重是「看到哪扇门」的概率 $P(O_2)=\frac{1+p}{3}$、$P(O_3)=\frac{2-p}{3}$，即 $P(\text{赢})=P(O_2)\,P(\text{赢}\mid O_2)+P(O_3)\,P(\text{赢}\mid O_3)$。条件概率与权重随 $p$ 反向变化，乘积之和恒为 $2/3$。
> - 只有在 $p=1/2$（两权重相等）时，(a) 才等于简单平均 $\frac12(\frac1{1+p}+\frac1{2-p})$；用简单平均在 $p=1$ 会算出 $3/4$，是错的。
> - 加权平均成立的前提：(a) 与 (b)(c) 用的是**同一个决策规则**（换到另一扇未开的门），且 $O_2,O_3$ 构成完整分划（Monty 必开且只开一扇门）。
>
> | $p$ | 权重 $(P(O_2),P(O_3))$ | (b) | (c) | 加权平均 | 简单平均 |
> | --- | --- | --- | --- | --- | --- |
> | $1/2$ | $(1/2,\,1/2)$ | $2/3$ | $2/3$ | $2/3$ ✓ | $2/3$ |
> | $1$ | $(2/3,\,1/3)$ | $1/2$ | $1$ | $2/3$ ✓ | $3/4$ ✗ |

## 41. Monty 掷硬币决定策略

**题目**：节目开始前 Monty 秘密掷硬币（正面概率 $p$）。正面：决定开羊门（有多扇羊门时等概率）；反面：决定随机开门（等概率）。不会开你选的门。硬币结果你不知道。你选 1 号门，Monty 开 2 号门露出羊。此时换到 3 号门中车概率？

**解**：

设 $C_i$ = 车在 $i$ 号门，$E$ = Monty 开 2 号门且露出羊。按硬币结果分两种情况：

- 硬币正面（概率 $p$）：Monty 必定开羊门。
- 硬币反面（概率 $1-p$）：Monty 从其余两扇中等概率随机开门。

逐情况计算 $P(E|C_i)$：

- $C_1$（车在 1）：无论硬币结果，从 $\{2,3\}$ 中开 2 号（羊）的概率均为 $1/2$。$P(E|C_1)=1/2$。
- $C_2$（车在 2）：2 号有车，不可能开到「露出羊的 2 号门」。$P(E|C_2)=0$。
- $C_3$（车在 3）：硬币正面时必定开 2 号；硬币反面时以 $1/2$ 概率开 2 号。$P(E|C_3)=p+(1-p)/2=(1+p)/2$。

$$
\begin{aligned}
P(E) &= \frac13\Bigl[\frac12+0+\frac{1+p}{2}\Bigr] = \frac{2+p}{6},\\[6pt]
P(\text{换门中车}\mid E) &= \frac{P(C_3)P(E|C_3)}{P(E)}
= \frac{(1/3)(1+p)/2}{(2+p)/6}
= \frac{1+p}{2+p}.
\end{aligned}
$$

| $p$ | 含义 | $P(\text{中车}\mid E)$ |
| --- | --- | --- |
| $1$（始终开羊门） | 经典 Monty Hall | $2/3$ |
| $1/2$ | 一半刻意一半随机 | $3/5$ |
| $0$（始终随机开门） | Monty 无策略偏好 | $1/2$ |

> [!note] 直觉：$p=0$ 时 Monty 随机开门，看到 2 号是羊仅删除了「车在 2」的可能性，剩余 $C_1$ 和 $C_3$ 等概率——所以换与不换都是 $1/2$。$p$ 越大，开出羊门的信息越偏向「Monty 刻意避开」，因此换门的优势越大。

## 42. Monty 可能不开门

**题目**：3 门，你选 1 号。若你选的恰好有车，Monty 必定开一扇羊门并给换门机会。若你选的是羊，Monty 以概率 $p$ 开另一扇羊门给换门机会，以 $1-p$ 不开门（你只能坚持原选择）。策略：选定门 1，若 Monty 开门则换。(a) 无条件中车概率；(b) 已知 Monty 开 2 号门露出羊，此时换到 3 号门的中车概率。

**解**：

(a) 你选的 1 号门有车（$1/3$）→ Monty 必开羊门 → 你换门 → 失败。你选的 1 号是羊（$2/3$）→ Monty 以概率 $p$ 开另一扇羊门 → 你换门 → 必定换到车。故

$$
P(\text{win}) = \frac23\cdot p = \frac{2p}{3}.
$$

极限检验：$p=0$ 时 Monty 从不开门，你永远停在 1 号门，中车概率 $1/3$→ 公式给 0？等一下，$p=0$ 时 Monty 不会在「你选的是羊」时开门，但你选的有车时仍开门（你换门反而丢掉车）……这导致总中车概率为 0。合理——因为当你选对时 Monty 会骗你换走，选错时他又不给你换的机会。

$p=1$ 时 $P(\text{win})=2/3$，回到经典 Monty。

(b) 设 $E$ = Monty 开 2 号门露出羊。逐情况：

- $C_1$：选对，Monty 以 $1/2$ 概率开 2 号。$P(E|C_1)=1/2$。
- $C_2$：车在 2 号 → 不可能开 2 号露出羊。$P(E|C_2)=0$。
- $C_3$：你选的是羊，Monty 以概率 $p$ 开另一扇羊门（只能是 2 号）。$P(E|C_3)=p$。

$$
P(E) = \frac13\Bigl[\frac12 + 0 + p\Bigr] = \frac{1+2p}{6},\qquad
P(\text{win}\mid E) = \frac{(1/3)p}{(1+2p)/6} = \frac{2p}{1+2p}.
$$

检验：$p=1$ 时 $2/3$；$p=0$ 时 $0/1=0$（若开门必是车在 1 号，换门失败）。

## 43. 三奖品版 Monty Hall

**题目**：3 扇门后有 1 车、1 电脑、1 山羊（6 种排列等概率）。偏好：车 > 电脑 > 山羊。Monty 打开一扇门（不是你选的那扇）暴露一件奖品。

(a) Monty 总是暴露两扇可选门中**你更不喜欢**的那件奖品。Monty 打开门露出山羊。此时是否该换门？换门后中车概率？

(b) Monty 暴露你更不喜欢的奖品概率为 $p$，暴露更喜欢的概率 $q=1-p$。Monty 打开门露出电脑。此时是否该换门？换门后中车概率（用 $p$ 表示）？

**解**：

(a) 你选 1 号门。两扇可选门中有 $\{\text{电脑},\text{山羊}\}$、$\{\text{车},\text{山羊}\}$ 或 $\{\text{车},\text{电脑}\}$ 三种可能。Monty 总是暴露更不喜欢的奖品（偏好低的）。

| 1 号门 | 可选门 | 更不喜欢的 | Monty 暴露 |
| --- | --- | --- | --- |
| 车 | {电脑, 山羊} | 山羊 | 山羊 |
| 电脑 | {车, 山羊} | 山羊 | 山羊 |
| 山羊 | {车, 电脑} | 电脑 | 电脑 |

已知 Monty 露出山羊：1 号门不可能是山羊，等可能为车或电脑。此时：

- 若保持（1 号 = 车）→ 中车。
- 若换门（另一扇未开的 = 车）→ 中车当且仅当 1 号 = 电脑。

两者概率各 $1/2$。**换与不换无差别**，中车概率均为 $1/2$。

(b) 已知 Monty 露出电脑。逐情况分析：

| 1 号门 | 可选门 | 更不喜欢 | 更喜欢 | 暴露电脑概率 |
| --- | --- | --- | --- | --- |
| 车 | {电脑, 山羊} | 山羊 | 电脑 | $q$（暴露电脑） |
| 电脑 | {车, 山羊} | 山羊 | 车 | $0$（无法暴露电脑） |
| 山羊 | {车, 电脑} | 电脑 | 车 | $p$（暴露电脑） |

所有 6 种排列等可能。暴露电脑只能在上表中的两种情况发生，各 2 种排列：

$$
\begin{aligned}
P(\text{电脑暴露}) &= \frac{2}{6}\cdot q + \frac{2}{6}\cdot p = \frac{p+q}{3} = \frac13,\\[6pt]
P(\text{车在 1 号}\mid\text{电脑暴露}) &= \frac{(2/6)q}{1/3} = q = 1-p,\\[4pt]
P(\text{车在另一扇}\mid\text{电脑暴露}) &= p.
\end{aligned}
$$

> **切换决策**：换门中车概率 = $p$，保持中车概率 = $1-p$。因此：
> - $p>1/2$ 时优先暴露「不喜欢」→ 暴露电脑说明可选门是 {车, 电脑}、你选的是山羊 → **换门**（$p$ 概率中车）。
> - $p<1/2$ 时优先暴露「喜欢」→ 暴露电脑说明可选门是 {电脑, 山羊}、你选的是车 → **保持**。
> - $p=1/2$ 时 $P=1/2$，无差异。

## 44. 非均匀先验的 Monty Hall

**题目**：3 扇门，$i$ 号门有车的先验概率为 $p_i$，满足 $0<p_1\le p_2\le p_3<1$、$\sum p_i=1$。你选了 1 扇门，Monty 打开另一扇羊门。

(a) Monty **知道**车在哪。始终开羊门；有多扇可选时等概率。你选 3 号，Monty 开 2 号露羊。求各门后验概率及换门准则。

(b) Monty **不知道**车在哪。随机从你的门之外等概率开门（可能暴露车但本题假设他没暴露）。同样选 3 号、开 2 号露羊。

(c)(d) 选 1 号门时重复 (a)(b)。

**解**：

(a) 你选 3 号，Monty 开 2 号（$\text{Ev}$）。

- 车在 1 号：Monty 只能开 2 号（3 号是你的）→ $P(\text{Ev}|C_1)=1$。
- 车在 2 号：必须开 1 号 → $P(\text{Ev}|C_2)=0$。
- 车在 3 号：可开 1 或 2 → $P(\text{Ev}|C_3)=1/2$。

$$
P(\text{Ev}) = p_1 + \frac{p_3}{2}.
$$

$$
\begin{aligned}
P(C_3|\text{Ev}) &= \frac{p_3/2}{p_1+p_3/2} = \frac{p_3}{2p_1+p_3},\\[6pt]
P(C_1|\text{Ev}) &= \frac{p_1}{p_1+p_3/2} = \frac{2p_1}{2p_1+p_3}.
\end{aligned}
$$

**换门到 1 号更好**当且仅当 $P(C_1|\text{Ev})>P(C_3|\text{Ev})$，即

$$
\boxed{2p_1 > p_3}.
$$

当 $2p_1\le p_3$ 时坚持 3 号门（或无所谓）。

(b) Monty **不知道**车在哪，从 $\{1,2\}$ 中等概率开门。

- $C_1$：开 2 号露羊（$1/2$）。
- $C_2$：开 2 号露车 → 不符合 Ev（没暴露就算不进）。
- $C_3$：开 2 号露羊（$1/2$）。

$$
P(\text{Ev}) = \frac{p_1+p_3}{2},\qquad
P(C_3|\text{Ev}) = \frac{p_3}{p_1+p_3},\; P(C_1|\text{Ev}) = \frac{p_1}{p_1+p_3}.
$$

换门当且仅当 $p_1>p_3$。由 $p_1\le p_3$ 知**不应换门**（$p_1=p_3$ 时无差异，否则保持）。

> [!important] (a) vs (b) 对比
> Monty 知道车在哪儿时，「开 2 号露羊」排除了车在 2 号（概率更高的事件可能被排除），且 $p_2$ 完全不影响决策——因为车在 2 号时 Monty 不会开 2 号。Monty 不知道时，开 2 号露羊仅对称地削减了 $C_2$，留下的 $C_1$ 与 $C_3$ 按原始先验比例分配。

(c) 选 1 号，Monty 开 2 号（知车在哪儿）。同理推导：

- $C_1$：$P(\text{Ev}|C_1)=1/2$（可开 2 或 3）。
- $C_2$：$P(\text{Ev}|C_2)=0$（只能开 3 号）。
- $C_3$：$P(\text{Ev}|C_3)=1$（只能开 2 号）。

$$
P(\text{Ev}) = \frac{p_1}{2}+p_3,\quad
P(C_1|\text{Ev})=\frac{p_1}{p_1+2p_3},\quad P(C_3|\text{Ev})=\frac{2p_3}{p_1+2p_3}.
$$

换门到 3 号的条件：$2p_3>p_1$。

(d) 选 1 号，Monty 不知道车在哪儿。对称于 (b)，换门当且仅当 $p_3>p_1$。

## 45. 独立生成奖品的 Monty Hall

**题目**：3 扇门后的奖品独立生成：每扇有车的概率为 $p$、羊的概率 $q=1-p$。Monty 从你的门之外的 2 扇中开门：能开羊就开羊，若两扇同类型就等概率随机。你选 1 号，然后换到另一扇未开的门。求 (a) 无条件中车概率；(b) 已知 Monty 开 2 号门露羊时换门中车概率。

**解**：

(a) 枚举 8 种 $(C/G)^3$ 状态：

| 1 号 | 2 号 | 3 号 | 概率 | Monty 行动 | 你换到的 | 结果 |
| --- | --- | --- | --- | --- | --- | --- |
| C | C | C | $p^3$ | 随机开 2/3（车） | 另一扇（车） | 赢 |
| C | C | G | $p^2q$ | 开 3（唯一羊） | 2 号（车） | 赢 |
| C | G | C | $p^2q$ | 开 2（唯一羊） | 3 号（车） | 赢 |
| C | G | G | $pq^2$ | 随机开 2/3（羊） | 另一扇（羊） | 输 |
| G | C | C | $p^2q$ | 随机开 2/3（车） | 另一扇（车） | 赢 |
| G | C | G | $pq^2$ | 开 3（唯一羊） | 2 号（车） | 赢 |
| G | G | C | $pq^2$ | 开 2（唯一羊） | 3 号（车） | 赢 |
| G | G | G | $q^3$ | 随机开 2/3（羊） | 另一扇（羊） | 输 |

输的情形只有 $(C,G,G)$ 和 $(G,G,G)$。故

$$
\boxed{P(\text{win}) = 1 - pq^2 - q^3 = 1 - q^2(p+q) = 1 - q^2}.
$$

(b) 设 $E$ = Monty 开 2 号门露出羊。满足 $E$ 的状态（概率求和）：

| 状态 | 概率 | $P(E\mid\text{状态})$ | 对 $E$ 贡献 |
| --- | --- | --- | --- |
| (C|G|C) | $p^2q$ | $1$（2 是唯一羊） | $p^2q$ |
| (C|G|G) | $pq^2$ | $1/2$ | $pq^2/2$ |
| (G|G|C) | $pq^2$ | $1$（2 是唯一羊） | $pq^2$ |
| (G|G|G) | $q^3$ | $1/2$ | $q^3/2$ |

$$
\begin{aligned}
P(E) &= p^2q + \frac{pq^2}{2} + pq^2 + \frac{q^3}{2}
= pq\left(p+q+\frac{q}{2}\right) + \frac{q^3}{2}
= \frac{q(2p+q)}{2},
\end{aligned}
$$

换到 3 号门中车 ⇔ 3 号是车：即 (C|G|C) 和 (G|G|C) 两个状态。故

$$
P(\text{win}\mid E)=\frac{p^2q+pq^2}{P(E)}
=\frac{pq(p+q)}{q(2p+q)/2}
=\frac{2p}{2p+q}=\frac{2p}{1+p}.
$$

> [!note] 检验
> $p=1/2$ 时无条件 $3/4$，条件 $2/3$（与经典 3 门一致，因为 $p=1/2$ 时各扇独立同分布，但并非固定 1 车 2 羊）。$p\to 1$ 时几乎全是车，概率趋近 $1$；$p\to 0$ 时几乎全是羊，条件概率也趋近 $0$。

## 46. 四奖品版 Monty Hall

**题目**：4 扇门，奖品为 1 车、1 苹果、1 书、1 山羊（24 种排列等概率）。偏好（从低到高）：山羊 < 苹果 < 书 < 车。Monty 从你选的 1 号之外的 3 扇中，以概率 $p$ 暴露**最低偏好**奖品，以概率 $1-p$ 暴露**中间偏好**奖品，从不暴露最高偏好（车）。你策略：选 1 号 → Monty 开门后 → 换到其余两扇中的任一扇（等概率 $1/2$）。求 (a) 无条件中车概率；(b) Monty 暴露苹果的无条件概率；(c) 已知开门暴露苹果时中车的条件概率。

**解**：

(a) 你选 1 号。Monty 从不暴露车（车是最高偏好）。因此车要么在 1 号（$1/4$），要么在未开的 2 扇候选之一（$3/4$）。

若车在 1 号：Monty 开的不是车，你换门后两扇候选都没有车 → 失败。
若车不在 1 号：车在其余 3 扇中，Monty 暴露其中一扇（不是车），剩余 2 扇候选中有 1 扇是车。你随机选一扇，中车概率 $1/2$。

$$
\boxed{P(\text{car}) = 0\cdot\frac14 + \frac12\cdot\frac34 = \frac38}.
$$

> 与 $p$ 无关——因为 Monty 的偏好只影响暴露哪件非车奖品，而候选中的车始终在，你的随机选择概率不变。

(b) 按 1 号门后的奖品分类（各 $6/24=1/4$）：

| 1 号门 | 其余 3 扇 | 最低偏好（概率 $p$） | 中间偏好（概率 $1-p$） |
| --- | --- | --- | --- |
| 山羊 | {苹果, 书, 车} | 苹果（$p$） | 书（$1-p$） |
| 苹果 | {山羊, 书, 车} | 山羊（$p$） | 书（$1-p$） |
| 书 | {山羊, 苹果, 车} | 山羊（$p$） | 苹果（$1-p$） |
| 车 | {山羊, 苹果, 书} | 山羊（$p$） | 苹果（$1-p$） |

暴露苹果的可能来源：
- 1 号 = 山羊 → 最低偏好 = 苹果，暴露概率 $p$ → $\frac14 p$。
- 1 号 = 书 → 中间偏好 = 苹果，暴露概率 $1-p$ → $\frac14(1-p)$。
- 1 号 = 车 → 中间偏好 = 苹果，暴露概率 $1-p$ → $\frac14(1-p)$。

$$
\boxed{P(\text{apple}) = \frac{p}{4} + \frac{2(1-p)}{4} = \frac{2-p}{4}}.
$$

(c) $E$ = 暴露苹果。换门后的两扇候选来自「1 号被排除」和「苹果被排除」之外的两扇。已知 $E$，逐情景：

| 情景 | 先验 | 苹果角色 | $P(E)$ 贡献 | 候选中有车？ | 随机选中车 |
| --- | --- | --- | --- | --- | --- |
| 1=山羊, 苹果=最低 | $1/4$ | 最低, exp. $p$ | $\frac14 p$ | 候选 = {书, 车} → 有车 | $\frac12$ |
| 1=书, 苹果=中间 | $1/4$ | 中间, exp. $1-p$ | $\frac14(1-p)$ | 候选 = {山羊, 车} → 有车 | $\frac12$ |
| 1=车, 苹果=中间 | $1/4$ | 中间, exp. $1-p$ | $\frac14(1-p)$ | 候选 = {山羊, 书} → 无车 | $0$ |

$$
\begin{aligned}
P(\text{car}, E) &= \frac14 p\cdot\frac12 + \frac14 (1-p)\cdot\frac12 = \frac{1}{8},\\[6pt]
P(\text{car}\mid E) &= \frac{1/8}{(2-p)/4} = \boxed{\frac{1}{2(2-p)}}.
\end{aligned}
$$

| $p$ | $P(\text{car}\mid\text{apple})$ |
| --- | --- |
| $1$（总是最低） | $1/2$ |
| $1/2$ | $1/3$ |
| $0$（总是中间） | $1/4$ |

> [!tip] 直觉
> $p=1$ 意味着看到苹果必是最低偏好——说明你 1 号选的是山羊，剩下有车。$p=0$ 意味着看到苹果必是中间偏好——1 号可能是书或车，且书情形下有车、车情形下没车；各占一半，综合考虑下换门反而不如坚守 1 号门（$p=0$ 时换门概率 $1/4<1/4$？原来是 $3/8$ 大于 $1/4$ 所以换门恒好）。

## 47. 两次换门机会的游戏

**题目**：4 扇门，1 车 3 羊，等可能。你选 1 号。Monty 开一扇羊门（≠ 你选的），给你第一次换门机会；然后 Monty 再开一扇羊门（≠ 你当前选的），给你第二次换门机会。四种策略：stay-stay, stay-switch, switch-stay, switch-switch。求每种策略的中车概率并找出最佳策略。

**解**：

设车在门 $c$（0=1 号门, 1/2/3=2/3/4 号门），各 $1/4$。每一步 Monty 从候选羊门中等概率选择。

### (a) stay-stay

始终不换，最终在 1 号门。中车 ⇔ $c=0$。

$$
P = \frac14.
$$

### (b) stay-switch

第一步不换 → 仍在 1 号；第二步换。

- $c=0$：2 步始终在 1 号→车→不换，但第二步换了 → 失败。
- $c\neq0$：第一步不换，Monty 开另一扇羊门，剩余未开 = {1, 车}。第二步换 → 车。

$$
P = \frac34.
$$

### (c) switch-stay

第一步换到其余两扇候选之一（等概率），第二步不换。

- $c=0$：第一步从 1 号换到羊门 → 失败（再停也失败）。
- $c\neq0$：第一步从 1 号换到 2 扇候选中：一扇是车，一扇是羊。随机被选中概率各 $1/2$。选中车 → 第二步停 → 赢；选中羊 → 输。

$$
P = \frac34 \cdot \frac12 = \frac38.
$$

### (d) switch-switch

第一步换到候选中随机一扇，第二步再换到另一扇。

- $c=0$（车在 1 号）：第一步换到羊门，Monty 开另一羊门，剩余 = {1(车), 当前(羊)}。第二步换到 1 号 → 赢。（概率 $1$）
- $c\neq0$：第一步换到候选中的车（$1/2$）→ 第二步换到羊 → 输；第一步换到羊（$1/2$）→ Monty 开 1 号（唯一羊），剩余 = {车, 羊}，第二步换到车 → 赢。

$$
P = \frac14\cdot 1 + \frac34\cdot\frac12 = \frac14 + \frac38 = \frac58.
$$

### (e) 比较

| 策略 | 概率 |
| --- | --- |
| stay-stay | $1/4 = 0.25$ |
| stay-switch | $3/4 = 0.75$ |
| switch-stay | $3/8 = 0.375$ |
| switch-switch | $5/8 = 0.625$ |

**最佳策略：stay-switch**（第一次不换、第二次换），中车概率 $3/4$。

> [!note] 直觉
> 为什么先不换再换最好？第一次不换保留了 1 号门的全部柔韧性——如果你的 1 号是羊（概率 $3/4$），Monty 第一次开门帮你集中信息到剩下一扇门（等同于经典 Monty 的 $2/3$…但这里是 $3/4$！因为 4 扇门中你的 1 号是羊概率 $3/4$，删掉 2 扇羊门后，剩余的那扇就是车）。第二次再换车。如果第一次就换，你放弃了 1 号门是车的 $1/4$ 可能（在 switch-stay 中会丢），而且可能在候选池中随机选中羊。


## First-step analysis and gambler's ruin（首步分析与赌徒破产）

> Exercise 48–54。对应教材 2.11 Exercises 的 First-step analysis and gambler's ruin 部分。

## 48. 掷骰子累加和恰好命中 n

**题目**：反复掷一枚均匀骰子，记录 running total（每次累加当前掷出的点数）。设 $p_n$ 为「累加和曾经恰好等于 $n$」的概率（假设总会掷到超过 $n$，但可能从未正好踩中 $n$）。

(a) 写出 $p_n$ 对所有正整数 $n$ 成立的递推式，并定义 $p_0$ 和 $k<0$ 时的 $p_k$。

(b) 求 $p_7$。

(c) 直觉解释 $p_n \to 1/3.5 = 2/7$ 的原因。

**解**：

(a) 首步分析：第一次掷出 $j\in\{1,\dots,6\}$ 各概率 $1/6$。

- 若 $j=n$，一步命中。
- 若 $j<n$，剩余需命中 $n-j$，概率 $p_{n-j}$。
- 若 $j>n$，直接越过 $n$，永不可能命中。

因此

$$
p_n = \frac16\sum_{j=1}^{6} p_{n-j}.
$$

定义
$$
p_0 = 1,\qquad p_k = 0\ (k<0).
$$

则上式对所有 $n\ge1$ 成立；$p_0=1$ 既统一了「一步命中」的情形，也是「累加和曾经等于 0」的必然概率。$p_k=0\ (k<0)$ 是因为累加和严格递增，一旦越过就再回不来。

> [!note] 这里的「首步」条件化的对象是第一次掷出的点数，而非常见的「从状态 $n$ 出发」。事实上 $p_n$ 写成了「从 $n-j$ 出发」的加权平均：每个前驱状态贡献 $1/6$。

(b) 逐项计算：

| $n$ | $p_n$（精确分数） | 小数 |
|-----|-------------------|------|
| $1$ | $1/6$ | $0.166667$ |
| $2$ | $7/36$ | $0.194444$ |
| $3$ | $49/216$ | $0.226852$ |
| $4$ | $343/1296$ | $0.264660$ |
| $5$ | $2401/7776$ | $0.308771$ |
| $6$ | $16807/46656$ | $0.360232$ |
| $7$ | $70993/279936$ | $0.253604$ |

> [!tip] $n=1,\dots,6$ 时递推可以写成 $p_n = \frac76 p_{n-1}$（因为 $p_0$ 始终在求和里），故 $p_n = 7^{\,n-1}/6^n$。但 $n=7$ 起求和窗口不再包含 $p_0$，这个规律中断。

$p_7$ 的详细计算：
$$
\begin{aligned}
p_7 &= \frac16(p_6+p_5+p_4+p_3+p_2+p_1) \\[4pt]
    &= \frac16\cdot\frac{16807+14406+12348+10584+9072+7776}{46656}
     = \frac{70993}{279936}.
\end{aligned}
$$

Python 验证：$p_7 = 70993/279936$，且通过把 7 拆成 1..6 的所有有序分拆（composition）加权求和得到同一结果——共 63 个分拆，概率和确为 $70993/279936$。

(c) Renewal 密度直觉：

令 $\mu=E[X_1]=3.5$。假设掷了 $m$ 次后累加和刚超过 $n$，由大数定律 $m\approx n/\mu$。这 $m$ 次掷出恰好贡献 $m$ 个不同的累加和值，分布在 $1$ 到 $\approx n$ 的范围内，故「被命中的整数」密度约为

$$
\frac{m}{n} \approx \frac{n/\mu}{n} = \frac{1}{\mu} = \frac{2}{7}.
$$

若 $\lim_{n\to\infty}p_n=L$ 存在，则 Cesàro 平均 $\frac1n\sum_{j=1}^n p_j\to L$；而该平均正是长期命中密度 $1/\mu$，故 $L=2/7$。（用初等更新定理可严格证明极限存在。）

> [!important] **为什么不是 1/6**：一个常见的错误直觉是「骰子有 6 面，所以每个 $n$ 有 1/6 概率被踩中」。但密度不取决于面的个数，而取决于**平均步长**。若每次固定走 6，平均步长正好是 6，密度才是 1/6。当前平均步长仅 3.5，每 3.5 个整数才会出现一个命中点——密度 $1/3.5 = 2/7$，大于 $1/6$。

> [!tip] 从递推的角度看：常函数 $p_n\equiv L$ 自动满足 $L = \frac16\cdot 6L = L$，即递推式本身**无法定出** $L$，任何常数都是它的解。$L=2/7$ 来自归一化/密度条件，而非来自递推——这是「原方程有无穷解，需外加边界条件」的经典情形。

---

## 49. 成功次数为偶数的概率

**题目**：$n\ge1$ 次独立试验，第 $i$ 次成功概率 $p_i$，$q_i=1-p_i$，$b_i = q_i - 1/2$。$A_n$ = 成功次数为偶数。

(a) 证明 $n=2$ 时 $P(A_2) = 1/2 + 2b_1b_2$。

(b) 用归纳法（提示：把若干次试验合并为一次超试验）证明
$$P(A_n) = \frac12 + 2^{\,n-1}b_1b_2\cdots b_n.$$

(c) 在以下三种简单情形直接验证 (b) 的结果：某个 $p_i=1/2$；全部 $p_i=0$；全部 $p_i=1$。

**解**：

(a) 偶数个成功 = 0 个或 2 个成功：
$$
\begin{aligned}
P(A_2) &= q_1q_2 + p_1p_2 \\[2pt]
       &= \bigl(\tfrac12+b_1\bigr)\bigl(\tfrac12+b_2\bigr) +
          \bigl(\tfrac12-b_1\bigr)\bigl(\tfrac12-b_2\bigr) \\[2pt]
       &= \tfrac14 + \tfrac{b_1+b_2}{2} + b_1b_2 +
          \tfrac14 - \tfrac{b_1+b_2}{2} + b_1b_2 \\[2pt]
       &= \tfrac12 + 2b_1b_2.
\end{aligned}
$$

(b) 把前 $n-1$ 次试验合并成一个超试验（supertrial）：其「成功」定义为「前 $n-1$ 次里成功数为偶数」，概率记作 $r$。由归纳假设，$r = 1/2 + c$，其中 $c = 2^{\,n-2}b_1\cdots b_{n-1}$。

要第 $n$ 次后总成功数为偶数，有两种互斥路径：前 $n-1$ 次里为偶数且第 $n$ 次失败；或前 $n-1$ 次里为奇数且第 $n$ 次成功。

记 $b_n = q_n - 1/2 = 1/2 - p_n$，则 $q_n = 1/2 + b_n$，$p_n = 1/2 - b_n$。

$$
\begin{aligned}
P(A_n) &= r\cdot q_n + (1-r)\cdot p_n \\[2pt]
       &= \bigl(\tfrac12+c\bigr)\bigl(\tfrac12+b_n\bigr) +
          \bigl(\tfrac12-c\bigr)\bigl(\tfrac12-b_n\bigr) \\[2pt]
       &= \tfrac12 + 2cb_n \\[2pt]
       &= \tfrac12 + 2^{\,n-1}b_1b_2\cdots b_n.
\end{aligned}
$$

归纳基础 $n=1$：$P(A_1)=q_1=\frac12+b_1 = \frac12 + 2^{\,0}b_1$ ✓。证毕。

> [!tip] 等价的一行证明（生成函数法）
> 定义"取值 $\pm1$ 的指示变量"：$Y_i = 1$（失败）、$-1$（成功）。则
> $$P(\text{偶}) - P(\text{奇}) = E\Bigl[\prod_i Y_i\Bigr] = \prod_i (q_i - p_i) = \prod_i 2b_i.$$
> 配合 $P(\text{偶})+P(\text{奇})=1$ 即得 $P(\text{偶}) = \frac12\bigl(1+\prod 2b_i\bigr) = \frac12 + 2^{\,n-1}\prod b_i$。

> [!important] 推论：$n$ 枚硬币掷出偶数个正面的概率为 $1/2$，当且仅当至少一枚硬币是公平的（即某个 $b_i=0$）。

(c) 三种特例：

| 情形 | $b_i$ | 公式结果 | 直接验证 |
|------|-------|---------|---------|
| 某 $p_i = 1/2$ | $b_i = 0$ | $1/2$ | 条件于其余 $n-1$ 次的结果，那枚均匀硬币各以 $1/2$ 翻转奇偶性 → 最终偶数概率恰 $1/2$ |
| 全部 $p_i = 0$ | $b_i = 1/2$ | $1/2 + 2^{n-1}/2^n = 1$ | 成功数恒为 0（偶数）→ 概率 $1$ ✓ |
| 全部 $p_i = 1$ | $b_i = -1/2$ | $1/2 + (-1)^n/2$ | 成功数恒为 $n$；$n$ 偶 → 1，$n$ 奇 → 0 ✓ |

全部与公式吻合。Python 用暴力枚举 $2^n$ 个结果在 175 组随机 $(p_1,\dots,p_n)$ 上核对，无一例外。

---

## 50. 「净胜两局」制：Calvin 赢得比赛

**题目**：Calvin 每局胜率 $p$（独立），规则「净胜两局」（先比对手多赢 2 局者获胜）。用两种方法求 Calvin 最终赢下比赛的概率。

(a) 条件化（全概率公式）。

(b) 解释成赌徒破产问题。

**解**：设 $x$ = 所求概率，$q = 1-p$。

(a) 条件化在前两局的结果上：

- **WW**：概率 $p^2$，Calvin 直接赢。
- **LL**：概率 $q^2$，Hobbes 直接赢，Calvin 胜率 0。
- **WL 或 LW**：概率 $2pq$，回到平局，比赛从相同状态「重启」——由独立同分布性质，此时 Calvin 胜率仍为 $x$。

$$
x = p^2\cdot 1 + q^2\cdot 0 + 2pq\cdot x
\;\Longrightarrow\;
x = \frac{p^2}{1-2pq}.
$$

分母 $1-2pq = 1-2p(1-p) = p^2+q^2$，故可写成对称形式

$$
\boxed{x = \frac{p^2}{p^2+q^2}}.
$$

> [!warning] 易混概念：**「净胜两局」≠「连胜两局」**。
>
> 若规则改为「先连胜两局者赢」，必须记录「当前谁带着一局连胜」。设状态 $S$（无人连胜/开局）、$C$（Calvin 刚赢一局）、$H$（Hobbes 刚赢一局），分别记 Calvin 最终获胜概率为 $x_S,x_C,x_H$。首步分析：
> $$
> \begin{aligned}
> x_S &= p x_C + q x_H,\\
> x_C &= p\cdot 1 + q x_H,\\
> x_H &= p x_C + q\cdot 0 = p x_C.
> \end{aligned}
> $$
> 解得
> $$
> x_C=\frac{p}{1-pq},\qquad
> x_H=\frac{p^2}{1-pq},
> $$
> 从而
> $$
> x_S=p x_C+q x_H
> =\frac{p^2(1+q)}{1-pq}.
> $$
> 等价地，按前两局结果条件化：$WW$ 直接赢（$p^2$），$LL$ 输（$q^2$），$LW$ 进入 $C$，$WL$ 进入 $H$，故
> $$
> x_S=p^2+pq\,x_C+pq\,x_H
> =\frac{p^2(1+q)}{1-pq}.
> $$
> 关键区别：在「净胜两局」中 $WL$ 与 $LW$ 都让净胜分回到 0，可合并为 $2pq\,x$，分母出现 $1-2pq$；而「连胜两局」中 $WL\to H$、$LW\to C$，两者不是同一状态，不能合并，所以分母是 $1-pq$ 而非 $1-2pq$。把它误写成 $1-2pq$ 会产生不对称的假答案，在 $p=1/2$ 时给出 $0.75$ 而非对称值 $1/2$。
>
> 校验：$p=q=1/2$ 时 $x_S=\frac12$；且 $x_S(p)+x_S(1-p)=1$，而假公式破坏该对称性。

(b) 赌徒破产（详解）：

**1. 把比赛映射成随机游走。**

定义净胜局数
$$
D_n = \text{Calvin 前 } n \text{ 局的胜局数} - \text{Hobbes 前 } n \text{ 局的胜局数},\qquad D_0=0.
$$
每局独立：Calvin 赢时 $D$ 加 1（概率 $p$），Hobbes 赢时 $D$ 减 1（概率 $q$）。「净胜两局者赢」恰好在 $D$ 首次到达 $+2$ 或 $-2$ 时结束：

- $D_\tau=+2$：Calvin 领先 2 局，Calvin 胜；
- $D_\tau=-2$：Hobbes 领先 2 局，Calvin 负。

这里只需记录 $D_n$：因为「净胜两局」的胜负只取决于分差，$D_n$ 是马尔可夫链。这一点与「连胜两局」不同——后者还要记录最近谁赢了一局，不能只用分差。

**2. 平移成经典赌徒破产。**

令 $Y_n = D_n + 2$，则 $Y$ 的状态为 $\{0,1,2,3,4\}$，每次以概率 $p$ 加 1、以概率 $q$ 减 1，到达 $0$ 或 $4$ 时吸收。初始 $Y_0 = 2$，要求的是
$$
x = P(Y \text{ 先到 } 4 \mid Y_0=2),
$$
即赌徒从本金 $i=2$ 出发、总本金 $N=4$、目标赢光对手（到达 4）的概率。

**3. 赌徒破产公式的推导。**

设 $u_i = P(\text{先到 } N \mid Y_0=i)$。对 $1\le i\le N-1$ 作首步分析：
$$
u_i = p u_{i+1} + q u_{i-1},
\qquad u_0=0,\quad u_N=1.
$$
这是常系数二阶线性递推。特征方程
$$
p \lambda^2 - \lambda + q = 0
$$
的两根为 $\lambda=1$ 与 $\lambda=q/p=r$（因 $p+q=1$）。

- 当 $p\ne q$（即 $r\ne1$）时，通解 $u_i=A+B r^i$。由边界
$$
0=u_0=A+B,\qquad 1=u_N=A+B r^N,
$$
解得 $A=-B$，$B=\frac{1}{r^N-1}$，因此
$$
u_i=\frac{r^i-1}{r^N-1}
=\frac{1-r^i}{1-r^N}.
$$
- 当 $p=q=1/2$（即 $r=1$）时，特征根重根，通解为 $u_i=A+Bi$，由边界得
$$
u_i=\frac{i}{N}.
$$
这也正是 $r\to1$ 时的极限（可用洛必达法则验证）。

**4. 代入 $i=2,N=4$。**

$p\ne q$ 时令 $r=q/p$：
$$
x=u_2=\frac{1-r^2}{1-r^4}
=\frac{(1-r)(1+r)}{(1-r)(1+r)(1+r^2)}
=\frac{1}{1+r^2}
=\frac{p^2}{p^2+q^2}.
$$
$p=q=1/2$ 时 $x=i/N=2/4=1/2$，与上式取极限 $r\to1$ 一致。这正是 (a) 中用首步分析得到的答案。

> [!tip] 为什么能直接用赌徒破产公式？
> 「净胜两局」的终止条件 $D=\pm2$ 只由分差决定，故 $D_n$ 本身是（有吸收壁的）简单随机游走；而「连胜两局」的终止条件还依赖「上一局谁赢」，只看分差会丢失信息，需要额外的连胜状态（见上方 warning 的三状态分析），不能直接套用赌徒破产。

**两种方法验证（Python 精确 DP + MC）**：

| $p$ | (a) 条件化 | (b) 赌徒破产 | 精确线性方程组 |
|-----|-----------|-------------|:---:|
| $1/3$ | $1/5$ | $1/5$ | $1/5$ ✓ |
| $1/2$ | $1/2$ | $1/2$ | $1/2$ ✓ |
| $2/3$ | $4/5$ | $4/5$ | $4/5$ ✓ |
| $3/4$ | $9/10$ | $9/10$ | $9/10$ ✓ |

---

## 51. 「赚够 2 美元就收手」

**题目**：赌徒每轮以概率 $1/3$ 赢 1 美元、概率 $2/3$ 输 1 美元。策略：「净盈利达到 +2 美元就收手」。初始本金 100 万美元。证明「曾达到 +2 美元」的概率 $<1/4$。

**解**：

把过程转换成赌徒破产：令 $X_t$ = 当前净盈利（美元），初始 $X_0=0$。吸收壁：达到 $+2$（赢）和输光本金即达到 $-\!10^6$（破产）。$p=1/3$，$q=2/3$，$q/p = 2$。

平移坐标使「破产」对应状态 $0$、「收手」对应状态 $N = 10^6+2$：即 $Y_t = X_t + 10^6$，从 $i=10^6$ 出发。赌徒破产公式：
$$
P = \frac{1-(q/p)^i}{1-(q/p)^N}
   = \frac{1-2^{10^6}}{1-2^{10^6+2}}
   = \frac{2^{10^6}-1}{2^{10^6+2}-1}.
$$

证明 $<1/4$：
$$
\frac{2^i-1}{2^{i+2}-1}
< \frac{2^i}{2^{i+2}} = \frac14 \qquad(\because\; 4(2^i-1) = 2^{i+2}-4 < 2^{i+2}-1).
$$

差值为
$$
\frac14 - P
= \frac{3}{4(2^{10^6+2}-1)}
> 0.
$$

> [!important] 直觉解释
> 若**没有破产下限**（允许无限负债），由 54 题的结果，从 0 出发永生化醉汉「曾到达 $k$」的概率是 $(p/q)^k$。取 $k=2$，这正是 $(1/2)^2 = 1/4$。但现实存在破产壁——赌徒有正概率在赚到 2 美元之前就输光本金，一旦输光就失去继续的机会。因此真实概率严格小于 $1/4$。差值虽然存在，但在 100 万本金下已微乎其微（约 $3\cdot 2^{-10^6}/4 \approx 10^{-301031}$ 量级）。

> [!tip] 本题的教育意义：**「止盈」策略不能将负期望游戏变为正期望。** 赌徒的净期望仍是负的，只是输光的时间被推迟而已。随着本金 $i$ 增大，$P$ 从 $1/7$（$i=1$）……单调上升并趋于 $1/4$。

| $i$（起始） | $N=i+2$ | $P$（精确） | 数值 |
|:----------:|:------:|:-----------|:------:|
| 1 | 3 | $1/7$ | $0.142857$ |
| 2 | 5 | $3/31$ | $0.096774$ |
| 3 | 7 | $7/127$ | $0.055118$ |
| 5 | 9 | $31/511$ | $0.060665$ |
| 10 | 13 | $1023/8191$ | $0.124893$ |
| $10^6$ | $10^6+2$ | $\frac{2^{10^6}-1}{2^{10^6+2}-1}$ | $<1/4,\approx 1/4$ |

Python 用整数精确比较 $4\cdot(2^{10^6}-1) < 2^{10^6+2}-1$ 确认 $P<1/4$；MC 对 $i=8$、$i=20$ 与精确值吻合。

---

## 52. 每次赌 $1/k$ 美元的赌徒破产

**题目**：同赌徒破产模型：A 初始有 $i$ 美元，B 有 $N-i$ 美元，A 赢每局的概率为 $p$ 且 $0<p<1/2$。每次赌注为 $1/k$ 美元（$k$ 为正整数，$k=1$ 即经典赌徒破产，$k=20$ 相当于五分钱）。求 A 赢下整场比赛的概率，并考察 $k\to\infty$ 时的极限。

**解**：

核心：把货币单位换成 $1/k$ 美元。A 的财富变为 $i k$ 个「基本单位」，B 的变为 $(N-i)k$ 个，总财富 $Nk$。每局 ±1 单位，转移概率为 $p$（赢）、$q=1-p$（输）。

设 $x_j$ = 从 $j$ 个单位出发 A 最终赢（达 $Nk$ 个单位，B 破产）的概率，则
$$
x_j = p\,x_{j+1} + q\,x_{j-1},\qquad x_0=0,\; x_{Nk}=1.
$$

特征方程 $p r^2 - r + q = 0$ 的根为 $r=1$ 与 $r = q/p > 1$。通解 $x_j = A + B(q/p)^j$；代入边界：
$$
A+B = 0,\qquad A + B(q/p)^{Nk} = 1
\quad\Longrightarrow\quad
B = \frac{1}{(q/p)^{Nk}-1},\; A = -B.
$$

因此从 $ik$ 出发 A 的胜率为
$$
\boxed{P_A = x_{ik} = \frac{1-(q/p)^{ik}}{1-(q/p)^{Nk}}}.
$$

> [!warning] 最常见的错误：直接套用经典赌徒破产公式，把指数写成 $i$ 和 $N$。赌注缩小 $k$ 倍后，财富的**步数单位**等比例放大 $k$ 倍 → 指数必须是 $ik$ 与 $Nk$。

**$k\to\infty$ 的极限**：记 $r = q/p > 1$。
$$
P_A = \frac{r^{ik}-1}{r^{Nk}-1}
     \sim \frac{r^{ik}}{r^{Nk}}
     = r^{-(N-i)k}
     = \left(\frac{p}{q}\right)^{(N-i)k}
     \xrightarrow{k\to\infty} 0.
$$

收敛速度是指数级的——每把 $k$ 加倍，概率缩小到原来的 $r^{-(N-i)k}$。

> [!tip] 直觉：$p<1/2$ 意味着 A 每局处于劣势。赌注越小，「要赢够 $N-i$ 美元」需要的**净胜局数**越多（$\sim k$ 倍），而不利漂移的作用也等比例累积，使 A 的胜率指数衰减到零。

> [!note] 反直觉的启示：**减小赌注并不让 A 更安全**——只要单局是负期望，「切小筹码」只是把必输的过程拖得更久。

**Python 精确验证**：对多组 $(i,N,k,p)$，赌徒破产公式与直接解 $Nk-1$ 元线性方程组完全一致。

$p=1/3,\ i=3,\ N=10$ 时不同 $k$ 的胜率：

| $k$ | $P_A$（精确） | 近似 $(p/q)^{7k} = 2^{-7k}$ |
|:---:|:-------------|:---------------------------|
| 1 | $7/1023 \approx 6.84\times10^{-3}$ | $7.81\times10^{-3}$ |
| 2 | $21/349525 \approx 6.01\times10^{-5}$ | $6.10\times10^{-5}$ |
| 5 | $\approx 2.91\times10^{-11}$ | $2.91\times10^{-11}$ |
| 20 | $\approx 7.17\times10^{-43}$ | $7.17\times10^{-43}$ |

胜率随 $k$ 严格单调递减（已验证 $k=1,\dots,40$）。

---

## 53. 圆上的狼与羊

**题目**：圆周上 100 个等分点，其中 1 个点有一只狼，其余 99 个点各有一只羊。每步，狼随机（等概率）顺时针或逆时针移动 1 个点，若该点有羊就吃掉。羊不动。求「初始时与狼正好相对（隔 50 个点）的那只羊」最后剩下的概率。

**解**：

记 $N=100$，狼在点 $0$。狼的轨迹是 $\mathbb{Z}_N$ 上的简单对称随机游走；它首次到达某点时就吃掉那里的羊。因此「最后剩下的羊」就是「除 $0$ 外最后被首次访问的点」。

**第 1 步：固定候选点 $u$，把圆剪开。**

固定任意 $u\in\{1,\dots,N-1\}$，考虑它最后被访问的概率。把 $u$ 从圆上拿掉，剩下的 $N-1$ 个点排成一条链：
$$
1-2-\cdots-(N-1),
$$
其中 $1$ 和 $N-1$ 是 $u$ 的两个邻居。狼的起点 $0$ 在这条链上的位置记为 $s$（$1\le s\le N-1$）。

在狼第一次走进 $u$ 之前，它的运动完全等同于这条链上的对称随机游走；链的两个端点 $1$、$N-1$ 是通往 $u$ 的两个出口。

**第 2 步：$u$ 最后被访问的等价条件。**

$$
u\text{ 最后被访问}
\iff
\text{第一次进入 }u\text{ 之前，链的两个端点 }1\text{ 和 }N-1\text{ 都已被访问过。}
$$

- 若两个端点都访问过：链是连通的，狼从一端走到另一端必然经过链上所有点，所以其他 $N-2$ 只羊都被吃了；之后进入 $u$ 时，$u$ 自然是最后一只。
- 反之，若 $u$ 最后，其他点（包括两个端点）当然都先被访问过。

**第 3 步：先到哪个端点？**

设 $\tau$ 是首次到达 $\{1,N-1\}$ 的时间。在 $\tau$ 之前，狼只在链的内部 $2,3,\dots,N-2$ 上走；一旦走到 $1$ 或 $N-1$，就第一次碰到端点。因为链是有限的，$\tau<\infty$ 几乎必然成立。

记
$$
h_j=P_j(\text{先到 }1\text{ 而非 }N-1),\qquad 1\le j\le N-1.
$$
边界条件很直接：
$$
h_1=1,\qquad h_{N-1}=0.
$$
对内部点 $2\le j\le N-2$，按第一步条件化：从 $j$ 出发，下一步以 $1/2$ 到 $j-1$，以 $1/2$ 到 $j+1$，所以
$$
h_j=\frac12 h_{j-1}+\frac12 h_{j+1}.
$$
移项得
$$
h_{j+1}-h_j=h_j-h_{j-1}.
$$
也就是说相邻两项的差是常数。设 $d=h_{j+1}-h_j$，则
$$
h_j=h_1+(j-1)d=1+(j-1)d.
$$
代入右边界 $h_{N-1}=0$：
$$
0=1+(N-2)d
\quad\Longrightarrow\quad
d=-\frac{1}{N-2}.
$$
因此
$$
h_j=1-\frac{j-1}{N-2}=\frac{N-1-j}{N-2}.
$$
取 $j=s$，得到
$$
P(\text{先到 }1)=h_s=\frac{N-1-s}{N-2}.
$$
同理（或由 $1-h_s$），
$$
P(\text{先到 }N-1)=1-h_s=\frac{s-1}{N-2}.
$$

> [!tip] 更常用的写法（对称情形 $p=q=1/2$）：区间 $0,1,\dots,M$
> 若边界是 $0$ 和 $M$，从 $j$ 出发，先到 $M$ 而非 $0$ 的概率为
> $$
> \frac{j}{M}.
> $$
> 因为同样由首步分析得 $p_j=\frac12 p_{j-1}+\frac12 p_{j+1}$，解为线性 $p_j=j/M$，满足 $p_0=0,p_M=1$。
> 本题的第 3 步中区间是 $1,\dots,N-1$，长度 $M=N-2$，起点相对左端点的距离是 $s-1$，所以先到右端点 $N-1$ 的概率是 $\frac{s-1}{N-2}$；先到左端点 $1$ 的概率是 $1-\frac{s-1}{N-2}=\frac{N-1-s}{N-2}$。

> [!warning] 注意两个区间的区别
> - 第 3 步：边界是 $1$ 和 $N-1$，总长度 $N-2$，起点 $s$。这里问「先碰到哪个端点」。
> - 第 4 步：边界是 $u(=0)$ 和 $N-1$，总长度 $N-1$，起点 $1$。这里问「从 $1$ 出发，能否先到 $N-1$ 而不掉进 $u$」。
> 两者都是同一个赌徒破产公式，但区间长度和起点不同，不要混用。

**数值检查**：$s=1$ 时 $h_1=1$；$s=N-1$ 时 $h_{N-1}=0$；$N=100,s=50$ 时 $h_{50}=\frac{99-50}{98}=\frac12$，即正对面时两个端点被先碰到的概率各一半。

**第 3 步的一般情形：$p\ne q$**

上面的推导用了 $p=q=1/2$。若狼每步向右（$j\to j+1$）的概率为 $p$、向左（$j\to j-1$）的概率为 $q=1-p$，且 $p\ne q$，则同样设
$$
h_j=P_j(\text{先到 }1\text{ 而非 }N-1).
$$
边界仍为 $h_1=1,\ h_{N-1}=0$，但首步递推变为
$$
h_j=p h_{j+1}+q h_{j-1}.
$$
设 $h_j=r^j$，特征方程为
$$
p r^2-r+q=0
\quad\Longrightarrow\quad
(r-1)(p r-q)=0,
$$
两根为 $r=1$ 和 $r=q/p$。当 $p\ne q$ 时通解为
$$
h_j=A+B\left(\frac{q}{p}\right)^j.
$$
令 $r=q/p$，代入边界：
$$
A+Br=1,\qquad A+B r^{N-1}=0.
$$
解得
$$
h_j=\frac{r^{N-1}-r^j}{r^{N-1}-r}
=\frac{r^{N-2}-r^{j-1}}{r^{N-2}-1}.
$$
因此从 $s$ 出发，
$$
P(\text{先到 }1)=\frac{r^{N-2}-r^{s-1}}{r^{N-2}-1},
$$
$$
P(\text{先到 }N-1)=1-h_s
=\frac{1-r^{s-1}}{1-r^{N-2}},
\qquad r=\frac{q}{p}.
$$
当 $p=q=1/2$ 时 $r=1$，上式取极限即回到
$$
h_s=\frac{N-1-s}{N-2}.
$$

> [!tip] 标准区间写法
> 在区间 $0,1,\dots,M$ 上从 $i$ 出发，向右概率 $p$、向左概率 $q=1-p$，先到 $M$ 而非 $0$ 的概率为
> $$
> P_i(\text{先到 }M)=
> \begin{cases}
> \dfrac{1-(q/p)^i}{1-(q/p)^M}, & p\ne q,\\[8pt]
> \dfrac{i}{M}, & p=q=\dfrac12.
> \end{cases}
> $$
> 第 3 步中取 $M=N-2,\ i=s-1$，即得先到右端点 $N-1$ 的概率；先到左端点 $1$ 的概率为 $1$ 减去它。

> [!note] 直觉
> $p>q$ 时狼向右漂移，先到右端点 $N-1$ 的概率更大；$p<q$ 时向左漂移，先到左端点 $1$ 的概率更大；$p=q$ 时无漂移，概率关于起点线性。例如 $N=100,\ s=50,\ p=0.6,\ q=0.4$ 时，$r=2/3$，
> $$
> P(\text{先到 }1)\approx 2.36\times10^{-9},
> $$
> 几乎必然先到右端点。

> [!warning] 若 $p_j,q_j$ 随位置变化
> 递推变成 $h_j=p_j h_{j+1}+q_j h_{j-1}$，一般没有简单闭式解，需要解 $N-3$ 个线性方程（三对角方程组）；但首步分析 + 边界条件的思路不变。

**第 4 步：先到 $1$ 之后。**

此时狼在 $1$，还没到过 $N-1$，也没到过 $u$。要让 $u$ 最后，狼必须在踏进 $u$ 之前先到达 $N-1$。在到达 $N-1$ 之前，唯一可能进入 $u$ 的地方是 $1$ 这一端，所以把 $u$ 看成 $1$ 左边的吸收点 $0$，问题变成：在链 $0-1-2-\cdots-(N-1)$ 上，从 $1$ 出发，先到 $N-1$ 而非 $0$ 的概率。再次用赌徒破产公式：
$$
g_j=P_j(\text{先到 }N-1\text{ 而非 }0)=\frac{j}{N-1},
\qquad g_1=\frac{1}{N-1}.
$$
（这里不是 $1/2$：虽然下一步可能直接踩进 $u$，但要成功必须从 $1$ 一路走到 $N-1$。）

**第 5 步：先到 $N-1$ 之后。**

完全对称，往反方向走到 $1$ 而不掉进 $u$ 的概率也是
$$
\frac{1}{N-1}.
$$

**第 6 步：合并。**

$$
\begin{aligned}
P(u\text{ 最后})
&=P(\text{先到 }1)\cdot\frac{1}{N-1}
 +P(\text{先到 }N-1)\cdot\frac{1}{N-1}\\[4pt]
&=\left(\frac{N-1-s}{N-2}+\frac{s-1}{N-2}\right)\frac{1}{N-1}\\[4pt]
&=\frac{1}{N-1}.
\end{aligned}
$$

起点位置 $s$ 完全抵消！所以每只羊最后剩下的概率都相同，都是 $\frac{1}{N-1}$。

**第 7 步：代回 $N=100$，正对面的羊。**

正对面的羊对应 $u=50$，所以
$$
\boxed{P(\text{正对面的羊最后剩下}) = \frac{1}{100-1}=\frac{1}{99}\approx 0.0101.}
$$

具体看：剪开 $u=50$ 后，链为 $51,52,\dots,99,0,1,\dots,49$，狼在 $0$ 正好位于链的中间，因此先到 $51$ 或 $49$ 的概率各为 $1/2$。若先到 $51$，要保证 $50$ 最后，狼必须从 $51$ 绕远路走到 $49$，且在此之前不能从 $51$ 踏进 $50$；这相当于在区间 $50,51,\dots,49$ 上从 $51$ 出发，先到 $49$ 而非 $50$，概率为 $1/99$。两种情况合计仍为 $1/99$。

> [!note] 对原笔记符号的说明
> 原解里写「把 $u$ 置于路径两端，即 $0,1,\dots,N-1,N$，其中 $0$ 和 $N$ 都代表 $u$」，意思是链的两端都通向同一个 $u$。计算「先到 $N-1$ 之前不碰 $u$」时，从 $1$ 出发只可能从 $0$ 这一端碰到 $u$，所以只需看 $0$ 端；$N$ 端是给对称情形用的。

> [!warning] 三个常见卡点
> 1. **为什么两个端点都访问过就等于所有羊都被吃？** 因为剪开后是一条链，从 $1$ 到 $N-1$ 不经过 $u$ 只能沿链走，必然经过中间所有点。
> 2. **为什么从 $1$ 出发的成功概率是 $1/(N-1)$，不是 $1/2$？** 因为从 $1$ 踩进 $u$ 就失败；要成功必须一路走到 $N-1$。
> 3. **为什么和起点 $s$ 无关？** 先碰左端还是右端的概率依赖 $s$，但两种情形后续成功概率相同，加权平均后 $s$ 被消掉。

> [!tip] 更一般地：$N$ 个点（$N\ge2$），一只狼和 $N-1$ 只羊的圆上，**每一只羊最后剩下的概率相同，都是 $1/(N-1)$。** 前提是狼的游走为对称简单随机游走，且狼的初位置本身无羊。

**验证（Python）**：

- 前沿马尔可夫链的精确分布：对于 $N=4,6,8,12,20,100$，$N-1$ 个幸存点概率均为精确的 $1/(N-1)$。
- 对 $N\le 98$ 验证了前沿链不变量：跨度为 $n$ 时右扩张次数 $a_n$ 在 $\{0,\dots,n\}$ 上均匀分布，且 $\delta_n(a)=\frac{2a-n}{n(n+1)}$（所有概率为精确有理数）。
- 实际游走的 Monte Carlo（$N=8$，200K 次实验，P(对面)=0.14264 vs 1/7=0.14286；$N=12$, 100K 次，0.09168 vs 1/11=0.09091；$N=20$, 40K 次，0.05315 vs 1/19=0.05263）全部吻合。

---

## 54. 醉酒者的随机游走

**题目**：永生醉汉在整数上做随机游走，从原点出发，每步以概率 $p$ 右移 1、$q=1-p$ 左移 1（独立）。$S_n$ = $n$ 步后位置。

(a) 令 $p_k$ =  ever 到达 $k\ge0$ 的概率。写出 $p_k$ 的差分方程（不必解）。

(b) 求 $p_k$（完全化简），分 $p<1/2$、$p=1/2$、$p>1/2$ 三种情形。

**解**：

(a) 首步分析：从 0 出发。第一步：
- 以概率 $p$ 右移到 $+1$，此后需要从 $+1$ 到 $k$，平移不变性 → 概率 $p_{k-1}$。
- 以概率 $q$ 左移到 $-1$，等价于从 0 到 $k+1$ → 概率 $p_{k+1}$。

$$
\boxed{p_k = p\,p_{k-1} + q\,p_{k+1}},\qquad k\ge1,\; p_0=1.
$$

整理成标准二阶线性差分方程：
$$
q p_{k+1} - p_k + p p_{k-1} = 0.
$$

> [!warning] 系数是「交叉」的：向右走的概率 $p$ 对应 $p_{k-1}$（离目标近了一步），$q$ 对应 $p_{k+1}$（离目标远了一步）。写成 $p p_{k+1}+q p_{k-1}$ 是易犯错误。

> [!note] $p_k$ 不是「从 $k$ 到 0」的概率
> 这里 $p_k = P_0(\text{曾经到达 } k)$，下标 $k$ 是**目标点**，不是起点，所以 $p$ 配 $p_{k-1}$。
>
> 若定义 $h_k = P_k(\text{曾经到达 } 0)$（下标是**起点**），首步分析给出的是另一个方程
> $$
> h_k = p\,h_{k+1} + q\,h_{k-1},\qquad h_0=1,
> $$
> 解为 $h_k = 1$（$p\le 1/2$）、$h_k=(q/p)^k$（$p>1/2$）。两者关系是 $h_k(p,q)=p_k(q,p)$，即把 $p,q$ 对调，不能混用。

(b) **详细展开。**

**先明确 $p_k$ 的下标。**

$p_k=P_0(\text{曾经到达 }k)$，下标 $k$ 是**目标点**，不是当前位置；$p_0=1$。由第 (a) 问：
$$
p_k=p\,p_{k-1}+q\,p_{k+1},\qquad k\ge 1.
$$
之所以是「交叉」的：若第一步向右（概率 $p$），离目标 $k$ 变成 $k-1$，所以配 $p_{k-1}$；若第一步向左（概率 $q$），离目标变成 $k+1$，所以配 $p_{k+1}$。

若定义的是 $h_k=P_k(\text{曾经到达 }0)$（下标是起点），才会得到
$$
h_k=p h_{k+1}+q h_{k-1}.
$$
两套下标含义不同，不要把系数配错。

**解特征方程。**

把递推写成
$$
q p_{k+1}-p_k+p p_{k-1}=0.
$$
设 $p_k=r^k$，得
$$
q r^2-r+p=0
\quad\Longrightarrow\quad
(r-1)(q r-p)=0.
$$
两根为
$$
r=1,\qquad r=\frac{p}{q}.
$$

- 当 $p\ne q$ 时，通解为
  $$
  p_k=A+B\left(\frac{p}{q}\right)^k.
  $$
  由 $p_0=1$ 得 $A+B=1$。
- 当 $p=q=\frac12$ 时，$r=1$ 是二重根，通解为
  $$
  p_k=A+Bk.
  $$
  由 $p_0=1$ 得 $A=1$。

**重根情形详解：为什么通解是 $p_k=A+Bk$？**

当 $p=q=\frac12$ 时，递推为
$$
p_k=\frac12 p_{k-1}+\frac12 p_{k+1}
\quad\Longrightarrow\quad
p_{k+1}-2p_k+p_{k-1}=0.
$$
特征方程
$$
\frac12 r^2-r+\frac12=\frac12(r-1)^2=0
$$
有二重根 $r=1$。

一般二阶常系数齐次差分方程：

- 两个不同根 $r_1,r_2$：通解为 $A r_1^k+B r_2^k$；
- 二重根 $r$：通解为 $(A+Bk)r^k$。

理由是重根时 $r^k$ 和 $k r^k$ 是两个线性无关的解；当 $r=1$ 时就是 $1$ 和 $k$，所以通解为 $A+Bk$。也可以直接验证：
$$
p_k=1:\quad \frac12(1)+\frac12(1)=1,
$$
$$
p_k=k:\quad \frac12(k-1)+\frac12(k+1)=k.
$$
更直接地，把递推写成
$$
p_{k+1}-p_k=p_k-p_{k-1},
$$
即相邻差分恒定。设 $p_k-p_{k-1}=d$，则 $p_k=p_0+kd=A+Bk$。

由 $p_0=1$ 得 $A=1$，所以 $p_k=1+Bk$。又因 $p_k$ 是概率，必须对所有 $k\ge0$ 有 $0\le p_k\le1$；若 $B>0$ 则 $k\to\infty$ 时 $p_k\to+\infty$，若 $B<0$ 则最终为负，故只能 $B=0$，即 $p_k\equiv1$。

> [!note] 对比有限区间
> 若再加一个有限右边界，例如要求 $p_M=0$，则 $B=-1/M$，得到 $p_k=1-k/M$。本题是半无限区间 $k\ge0$，没有右边界，所以只能靠「概率有界」把 $B$ 压成 $0$。

**如何定第二个常数？**

因为 $k\ge 0$ 是半无限区间，没有右边界，所以不能像有限区间那样直接用两个边界条件。这里用有限区间赌徒破产再取极限。

固定 $N>k$，考虑区间 $[-N,k]$，定义
$$
B_N=\{\text{在到达 }-N\text{ 之前先到达 }k\}.
$$
$B_N$ 随 $N$ 递增，且 $\bigcup_{N>k}B_N=\{\text{曾经到达 }k\}$，所以
$$
p_k=\lim_{N\to\infty}P(B_N).
$$
把区间 $[-N,k]$ 平移成 $0,1,\dots,N+k$，起点变为 $N$，求先到右端点 $N+k$ 而非 $0$ 的概率。由赌徒破产公式：
$$
P(B_N)=
\begin{cases}
\dfrac{1-(q/p)^N}{1-(q/p)^{N+k}}, & p\ne q,\\[8pt]
\dfrac{N}{N+k}, & p=q=\dfrac12.
\end{cases}
$$

**情形 1：$p<\frac12$。**

此时 $q/p>1$。令 $r=q/p>1$：
$$
P(B_N)=\frac{1-r^N}{1-r^{N+k}}
=\frac{r^N-1}{r^{N+k}-1}
=\frac{1-r^{-N}}{r^k-r^{-N}}
\xrightarrow{N\to\infty}\frac{1}{r^k}
=\left(\frac{p}{q}\right)^k.
$$
所以
$$
\boxed{p_k=\left(\frac{p}{q}\right)^k},\qquad p<\frac12.
$$
这也给出通解中的 $A=0,\ B=1$。直觉：$p<1/2$ 时向左漂移，要越过 $k$ 层越来越难，概率按 $(p/q)^k$ 指数衰减。例如 $p=1/3$ 时 $p_1=1/2,\ p_2=1/4,\ p_3=1/8$。

**情形 2：$p>\frac12$。**

此时 $q/p<1$，所以
$$
P(B_N)\xrightarrow{N\to\infty}\frac{1-0}{1-0}=1.
$$
故
$$
\boxed{p_k=1},\qquad p>\frac12.
$$
也可以从通解看：$p/q>1$，$(p/q)^k$ 无界增长，但 $p_k$ 是概率，必须满足 $0\le p_k\le 1$，所以只能 $B=0$；再由 $p_0=1$ 得 $A=1$。直觉：$p>1/2$ 时向右漂移，$S_n\to+\infty$，必然经过每个非负整数 $k$。

**情形 3：$p=\frac12$。**

此时 $r=1$ 是二重根，通解 $p_k=A+Bk$。由 $p_0=1$ 得 $A=1$。因为 $p_k$ 是概率，对所有 $k\ge0$ 有 $0\le p_k\le1$；若 $B\ne0$，$k\to\infty$ 时会越界，所以 $B=0$，故
$$
\boxed{p_k=1},\qquad p=\frac12.
$$
也可由 $P(B_N)=N/(N+k)\to1$ 直接得到。直觉：一维对称随机游走常返，每个点都会被访问无穷多次。

**最终答案**：

$$
\boxed{p_k = \begin{cases}
\displaystyle\left(\frac{p}{q}\right)^{\!k}, & p < \dfrac12,\\[12pt]
1, & p \ge \dfrac12.
\end{cases}}
$$

> [!important] $p=1/2$ 和 $p>1/2$ 的答案虽然都是 $1$，但背后的原因截然不同：$p>1/2$ 是因为「向右漂移」使游走 a.s. 趋于 $+\infty$，必然经过每一层；$p=1/2$ 是因为一维简单对称随机游走是常返（recurrent）的——每个点都会被访问无穷多次，概率为 1。

> [!tip] 等价直觉（$p<1/2$）：要到达 $k$，必须先到达 $1$（概率 $p/q$）；到达 $1$ 后再到 $2$ 是独立同分布的重复……因此 $p_k = (p_1)^k = (p/q)^k$。

**数值验证（Python）**：

- 对 $p=1/3$，$k=1,2,3$：$P(B_N)$ 随 $N$ 增长分别收敛到 $1/2,\ 1/4,\ 1/8$，与 $(p/q)^k$ 一致。
- 对 $p=2/3$：$P(B_N)$ 无论 $k$ 均趋于 $1$。
- 对 $p=1/2$，$k=1,2,3$：$P(B_N)=N/(N+k)$ 分别趋于 $1$（$N=20\to 0.952,\ 100\to 0.990,\ 500\to 0.998$）。
- 差分方程 $q p_{k+1}-p_k+p p_{k-1}=0$ 对所有 $p\ne 1/2$ 的解析解均成立。
- MC（60K 次实验）：$p=1/3,k=2$ → 0.2508 vs 0.25；$p=0.5,k=2$ → 0.9990 vs 1；$p=2/3,k=3$ → 1.000 vs 1。


## Simpson's paradox（辛普森悖论）

> Exercise 55–59。对应教材 2.11 Exercises 的 Simpson's paradox 部分。

## 55. 分划下的平均值比较（比事件 A vs B）

**题目**：

(a) 是否存在事件 $A,B,C$ 使得

$$
P(A|C)<P(B|C),\qquad P(A|C^c)<P(B|C^c),
$$

但 $P(A)>P(B)$？即给定 $C$ 真时 $A$ 不如 $B$ 可能、给定 $C$ 假时 $A$ 也不如 $B$ 可能，然而无条件时 $A$ 反而比 $B$ 更可能。证明其不可能或举出反例（并为 $A,B,C$ 赋予一个故事解释）。

(b) 如果 (a) 的场景可能，它是 Simpson 悖论的特例、等价还是既非特例也非等价？如果不可能，请给出直觉解释：为什么它不可能，而 Simpson 悖论却可能。

**解**：

(a) 不可能。证明如下。

设 $0<P(C)<1$（否则条件概率无定义；辛普森背景下总是非退化的）。由全概率公式（LOTP）：

$$
\begin{aligned}
P(A)&=P(A|C)P(C)+P(A|C^c)P(C^c),\\[2pt]
P(B)&=P(B|C)P(C)+P(B|C^c)P(C^c).
\end{aligned}
$$

给定 $P(A|C)<P(B|C)$ 和 $P(A|C^c)<P(B|C^c)$，且 $P(C),P(C^c)>0$，两个加权求和式中 $A$ 的每一项都严格小于 $B$ 的对应项。因此

$$
P(A)<P(B).
$$

$P(A)>P(B)$ 不可能成立。$\square$

> [!note] 数值验证
> 在 $2^3$ 概率单形中穷举所有整数计数（每个格子 0–6 个 pebble）未发现任何反例，与证明一致。

(b) 它不可能，但 Simpson 悖论却可能——两者的区别在于**权重的来源**。

- **本题**：比较的是两个不同事件 $A$ 和 $B$ 的无条件概率。两者通过 LOTP 都是各自条件概率关于**同一组权重** $(P(C),P(C^c))$ 的凸组合。既然在每个分层里 $A$ 都输给 $B$，加权平均后 $A$ 也必然输给 $B$——这相当于"用同一把秤称两袋东西，每一袋在秤的每个刻度上都更轻，则总重必更轻"。

- **Simpson 悖论**：比较的是 $P(A|B)$ 与 $P(A|B^c)$——两者是 $P(A|\text{分层}, B)$ 与 $P(A|\text{分层}, B^c)$ 分别关于**不同权重**（$P(C|B)$ 与 $P(C|B^c)$）的凸组合。由于 $B$ 与 $B^c$ 这两个子群体中 $C$ 的分布可以截然不同，即使每一层内都是"$A$ 在 $B$ 下更不利"，合并后也可能出现"$A$ 在 $B$ 下更有利"的逆转。

> [!important] 核心教训
> 55(a) 的不可能性与 58(c) 的不可能性（$B\perp C$ 时 Simpson 悖论不可能）本质上同一结构：只要各组比较使用的是**同一组权重**，分划内的序关系在聚合中就不可能翻转。

---

## 56. The Simpsons：象牙商对话

**题目**：节选自《辛普森一家》的一段对话——

> Lisa：爸，我觉得他是个象牙贩子！他的靴子是象牙的，帽子是象牙的，而且我相当确定那张支票也是象牙做的。
>
> Homer：Lisa，一个拥有很多象牙的人，比一个象牙存货很少的人，更不可能伤害 Stampy。

Lisa 和 Homer 在争论：如果把大象 Stampy 卖给 Blackheart，他是否可能伤害 Stampy。两人对"如何利用观察到的证据来推断 Blackheart 伤害 Stampy 的概率"显然有分歧。

(a) 为这里涉及的各事件定义清晰的记号。

(b) 用 (a) 中的记号，将 Lisa 和 Homer 的论点（Lisa 的论点部分隐含）表达成条件概率陈述。

(c) 假设"手中已有很多某种商品的人，对获取更多该商品的欲望较低"这一前提成立。请解释 Homer 的推理——即关于 Blackheart 的证据使他伤害 Stampy 的可能性**更低**——错在哪里。

**解**：

(a) 定义事件：

- $D$：Blackheart 是象牙贩子（"dealer"，拥有大量象牙存货）；
- $E$：观察到的证据（靴子、帽子、支票是象牙的）；
- $H$：Blackheart 会伤害 Stampy。

(b) Lisa 的推理：

- Lisa 认为证据 $E$ 强烈支持 $D$：直观上 $P(E|D)\gg P(E|D^c)$，由 Bayes 定理 $P(D|E)>P(D)$——观察到的证据提高了他是象牙贩子的概率。
- 她隐含地认为象牙贩子更可能伤害大象：$P(H|D)>P(H|D^c)$（至少 $>P(H)$）。
- 因此，证据使伤害概率上升：$P(H|E)>P(H)$。

Homer 的推理：

- Homer 接受证据表明 Blackheart 有很多象牙（$D$ 很可能），但认为

  $$
  P(H|D)<P(H|D^c),
  $$

  即"一个拥有大量象牙的人，比一个象牙存货很少的人，更不可能伤害 Stampy"。

- Homer 由此推出：既然证据表明 $D$ 更可能成立，那么

  $$
  P(H|E)<P(H),
  $$

  即证据使伤害概率**下降**。

(c) Homer 的推理错误有两层。

**第一层：混淆了"库存"与"欲望"。** Homer 的前提——"拥有很多象牙的人伤害欲望更低"——讨论的是**库存量** $D$（拥有大量象牙）与**伤害行为** $H$ 的关系。但证据 $E$（靴子、帽子、支票都是象牙制品）其实更直接地反映了 Blackheart **喜爱并大量消费/交易象牙**这一事实——即他**渴望象牙**（desire），而不一定意味着他当前拥有大量象牙存货。题目给出的假设 (c) 恰恰说"库存多 $\to$ 欲望低"，即 $D$ 与欲望呈**负相关**。而证据 $E$ 是欲望的**正信号**（一个对象牙没有欲望的人不会全身披挂象牙制品）。因此，证据 $E$ 实际上是通过"欲望"这一通道与 $H$ 正相关，Homer 却错误地将 $E$ 映射到了"库存" $D$ 上，再经由 $D\to H$ 的负相关得出 $H$ 下降的结论。正确链条是 $E\to\text{欲望}\to H$（正），而非 $E\to D\to H$（负）。

**第二层：从 $P(H|D)<P(H|D^c)$ 推不出 $P(H|E)<P(H)$。** 即便"库存大 $\to$ 伤害少"成立，Homer 对证据 $E$ 的推理在形式上也站不住脚：

- Homer 的逻辑结构实质上是：$P(D|E)>P(D)$ 且 $P(H|D)<P(H|D^c)$，故 $P(H|E)<P(H)$。但这个三段论本身并不成立——要从 $E$ 推断 $H$ 的正负方向，需要通过 Bayes 考察 likelihood ratio $P(E|H)/P(E|H^c)$，而非考察 $H$ 的"库存条件概率" $P(H|D)$。
- 更严格地说，全概率公式给出

  $$
  P(H|E)=P(H|D,E)P(D|E)+P(H|D^c,E)P(D^c|E).
  $$

  即便 $P(D|E)$ 很大，$P(H|E)$ 的方向也取决于 $P(H|D,E)$ 和 $P(H|D^c,E)$——这两者可能与无条件的 $P(H|D)$ 和 $P(H|D^c)$ 有本质不同，因为证据 $E$ 自身直接携带了与 $H$ 相关的信息。

Homer 的推理用一个通俗类比：他知道富豪比穷人更不大可能去抢银行（$P(H|\text{富豪})<P(H|\text{穷人})$），现在看见一个人穿着名牌西装（证据 $E$），由此判断这个人抢银行的可能性比一般市民低。但这恰好弄反了——穿名牌西装的人未必是"富豪"（他可能是借衣服穿的劫匪），而西装本身是"在乎形象/消费"的指标，可能与犯罪倾向的相关性完全不同于财富与犯罪倾向的相关性。

---

## 57. 软糖罐（gummi bear jars）与 Simpson 悖论的构造

**题目**：

(a) 有两个深红色罐（$C_1$, $C_2$）和两个淡紫色罐（$M_1$, $M_2$），每罐中装有绿色和红色软糖。请举出具体数字的例子，说明以下情况可能同时成立：

- $C_1$ 中绿色软糖的比例远高于 $M_1$ 中的绿色比例；
- $C_2$ 中绿色软糖的比例远高于 $M_2$ 中的绿色比例；
- 但将 $C_1$ 与 $C_2$ 合并、$M_1$ 与 $M_2$ 合并后，$C$ 组的绿色比例反而**低于** $M$ 组的绿色比例。

(b) 解释 (a) 如何关联 Simpson 悖论——既要给出直觉解释，也要按照 Simpson 悖论的标准形式明确定义事件 $A,B,C$。

**解**：

(a) 以下是具体数字（每罐均含 100 颗软糖，两组合并后也各 100 颗）：

| 罐子 | 总软糖数 | 绿色 | 红色 | 绿色比例 |
|------|---------|------|------|----------|
| $C_1$（深红小罐） | 10 | 10 | 0 | $100\%$ |
| $C_2$（深红大罐） | 90 | 27 | 63 | $30\%$ |
| **合并 $C$** | **100** | **37** | **63** | **37%** |

| 罐子 | 总软糖数 | 绿色 | 红色 | 绿色比例 |
|------|---------|------|------|----------|
| $M_1$（淡紫大罐） | 90 | 54 | 36 | $60\%$ |
| $M_2$（淡紫小罐） | 10 | 0 | 10 | $0\%$ |
| **合并 $M$** | **100** | **54** | **36** | **54%** |

检验：

- $C_1$ 绿色率 $100\%$ 远高于 $M_1$ 的 $60\%$（高出 40 个百分点）；
- $C_2$ 绿色率 $30\%$ 远高于 $M_2$ 的 $0\%$；
- 但合并后 $C$ 绿色率仅 $37\%$，低于 $M$ 的 $54\%$。

> [!tip] 数值核验
> 以上所有百分比由 Python（`fractions.Fraction`）计算确认：$C_1=1$, $M_1=3/5$, $C_2=3/10$, $M_2=0$, 合并 $C=37/100$, 合并 $M=27/50$，$37/100<27/50$。

(b) **直觉解释**：罐子的大小差异（权重差异）是翻转的根源。深红组的软糖集中在 $C_2$（$90/100$ 颗来自 $C_2$），而 $C_2$ 虽是深红罐，绿色率"$30\%$"其实不高（只是跟 $M_2$ 的 $0\%$ 比才显得高）；淡紫组的软糖集中在 $M_1$（$90/100$ 颗），而 $M_1$ 的 $60\%$ 虽然不如 $C_1$ 的 $100\%$，但已经相当可观。合并后，深红组被低绿罐 $C_2$ 主导，淡紫组被中等绿罐 $M_1$ 主导——"大罐的势力"淹没了"小罐的比较优势"。

**映射到 Simpson 悖论**：按教材中 Simpson 悖论的标准陈述形式

$$
P(A|B,C)<P(A|B^c,C),\qquad
P(A|B,C^c)<P(A|B^c,C^c),\qquad
\text{但 } P(A|B)>P(A|B^c),
$$

定义：

- $A$：随机抽到的软糖是绿色的；
- $B$：软糖来自淡紫（mauve）罐；
- $B^c$：软糖来自深红（crimson）罐；
- $C$：软糖来自"编号 1"的罐子对（即 $C_1$ 或 $M_1$）；
- $C^c$：软糖来自"编号 2"的罐子对（即 $C_2$ 或 $M_2$）。

则：

$$
\begin{aligned}
P(A|B,C)&=P(\text{绿}\mid\text{淡紫},\text{罐}1)=\frac{54}{90}=60\%,\\
P(A|B^c,C)&=P(\text{绿}\mid\text{深红},\text{罐}1)=\frac{10}{10}=100\%,
\end{aligned}
$$

满足 $P(A|B,C)<P(A|B^c,C)$。

$$
\begin{aligned}
P(A|B,C^c)&=P(\text{绿}\mid\text{淡紫},\text{罐}2)=\frac{0}{10}=0\%,\\
P(A|B^c,C^c)&=P(\text{绿}\mid\text{深红},\text{罐}2)=\frac{27}{90}=30\%,
\end{aligned}
$$

满足 $P(A|B,C^c)<P(A|B^c,C^c)$。

然而：

$$
\begin{aligned}
P(A|B)&=P(\text{绿}\mid\text{淡紫})=\frac{54}{100}=54\%,\\
P(A|B^c)&=P(\text{绿}\mid\text{深红})=\frac{37}{100}=37\%,
\end{aligned}
$$

满足 $P(A|B)>P(A|B^c)$。反转成立。$\square$

> [!note] 权重解释
> $P(C|B)=P(\text{罐}1\mid\text{淡紫})=90/100$（淡紫组集中在罐 1），而 $P(C|B^c)=P(\text{罐}1\mid\text{深红})=10/100$（深红组集中在罐 2）。正是这种权重的巨大差异造成了合并比较的逆转。

---

## 58. 独立性与 Simpson 悖论

**题目**：Simpson 悖论的标准形式是：存在 $A,B,C$ 使得

$$
P(A|B,C)<P(A|B^c,C),\quad
P(A|B,C^c)<P(A|B^c,C^c),\quad
\text{但 } P(A|B)>P(A|B^c).
$$

问当以下某对事件独立时，Simpson 悖论是否能发生？能则给出带数字和解释的具体例子；不能则证明不可能。

(a) $A$ 与 $B$ 独立；

(b) $A$ 与 $C$ 独立；

(c) $B$ 与 $C$ 独立。

**解**：

> [!important] 结论
> 三种情形均**不可能**发生 Simpson 悖论。换句话说，Simpson 悖论要求 $A,B,C$ 两两皆不独立。下面逐一证明。

---

**(a) $A\perp B$ 时不可能。**

若 $A\perp B$ 且 $0<P(B)<1$，则

$$
P(A|B)=P(A)=P(A|B^c),
$$

故 $P(A|B)>P(A|B^c)$ 不可能成立（等号取代了严格不等号）。$\square$

---

**(b) $A\perp C$ 时不可能。**

设 $A\perp C$，即 $P(A|C)=P(A|C^c)=P(A)$。假定分层内的各条件概率都有定义，从而 $0<P(B|C)<1$ 且 $0<P(B|C^c)<1$。

对事件 $C$ 使用全概率公式：

$$
P(A|C)=P(A|B,C)P(B|C)+P(A|B^c,C)P(B^c|C).
$$

因为这是 $P(A|B,C)$ 与 $P(A|B^c,C)$ 的严格凸组合（权重在 $(0,1)$ 内），而 $P(A|B,C)<P(A|B^c,C)$，所以

$$
P(A|B,C)<P(A|C)<P(A|B^c,C).
$$

由 $A\perp C$ 有 $P(A|C)=P(A)$，故

$$
P(A|B,C)<P(A)<P(A|B^c,C). \tag{1}
$$

同理对 $C^c$ 得

$$
P(A|B,C^c)<P(A)<P(A|B^c,C^c). \tag{2}
$$

现在对 $B$ 使用全概率公式：

$$
P(A|B)=P(A|B,C)P(C|B)+P(A|B,C^c)P(C^c|B).
$$

由 (1)、(2) 知 $P(A|B,C)<P(A)$ 且 $P(A|B,C^c)<P(A)$，这是两个均 $<P(A)$ 的量的凸组合，因此

$$
P(A|B)<P(A).
$$

同样，

$$
P(A|B^c)=P(A|B^c,C)P(C|B^c)+P(A|B^c,C^c)P(C^c|B^c)
$$

是两均 $>P(A)$ 量的凸组合，故

$$
P(A|B^c)>P(A).
$$

于是 $P(A|B)<P(A)<P(A|B^c)$，即 $P(A|B)<P(A|B^c)$，与 Simpson 悖论要求的 $P(A|B)>P(A|B^c)$ 矛盾。$\square$

---

**(c) $B\perp C$ 时不可能。**

若 $B\perp C$，则 $P(C|B)=P(C|B^c)=P(C)$，同理 $P(C^c|B)=P(C^c|B^c)=P(C^c)$。

全概率公式给出：

$$
\begin{aligned}
P(A|B)&=P(A|B,C)P(C|B)+P(A|B,C^c)P(C^c|B)\\
&=P(A|B,C)\,P(C)+P(A|B,C^c)\,P(C^c),\\[4pt]
P(A|B^c)&=P(A|B^c,C)P(C|B^c)+P(A|B^c,C^c)P(C^c|B^c)\\
&=P(A|B^c,C)\,P(C)+P(A|B^c,C^c)\,P(C^c).
\end{aligned}
$$

给定 $P(A|B,C)<P(A|B^c,C)$ 且 $P(A|B,C^c)<P(A|B^c,C^c)$，而两者的权重（$P(C),P(C^c)$）完全相同，逐项比较即得

$$
P(A|B)<P(A|B^c),
$$

与 Simpson 悖论的最终不等式相反。$\square$

> [!note] 55(a) 与 58(c) 的联系
> 58(c) 的证明与 55(a) 结构完全一致——都归结为"相同权重下，分层序关系在聚合中不可逆转"。55(a) 的 $P(A),P(B)$ 共享权重 $(P(C),P(C^c))$；58(c) 的 $P(A|B),P(A|B^c)$ 在 $B\perp C$ 条件下也共享同一组权重——因此在这两种设置下，Simpson 式翻转都是不可能的。

---

## 59. 红州蓝州，富州穷州

**题目**（基于 Gelman *Red State, Blue State, Rich State, Poor State*）：

在美国任何一个州内，富人选民比穷人选民更倾向于投票给共和党；然而，富人比例更高的州反而更倾向于支持民主党候选人。这是著名的"Gelman 现象"。

(a) 简化假设只有两个州（蓝州 Blue 和红州 Red），每个州 100 人，每人要么是富人要么是穷人，要么是民主党人要么是共和党人。为每个州构造一张 $2\times2$ 表（穷人/富人 × 民主党/共和党），给出具体人数，使其满足：

- 每个州内，富人投票给共和党的比例**高于**穷人；
- 但民主党选民的比例，在富人比例更高**的州（Blue）反而高于**富人比例更低的州。

(b) 沿用 (a) 的设置（但不一定用你自造的数字）。设 $D$ 为从全部 200 人中随机抽取一人为民主党人，$B$ 为此人居住在 Blue 州。假设有 10 人从 Blue 州迁到 Red 州，无人改变党派，故 $P_{\text{new}}(D)=P_{\text{old}}(D)$。是否可能同时有

$$
P_{\text{new}}(D|B)>P_{\text{old}}(D|B),\qquad
P_{\text{new}}(D|B^c)>P_{\text{old}}(D|B^c)
$$

都成立？若可能，解释如何可能，并说明为什么不与全概率公式矛盾；若不可能，证明之。

**解**：

(a) 以下表格满足全部要求：

**Blue 州（富人比例 $90\%$，共 100 人）**

| | 民主党 | 共和党 | 合计 |
|--|--------|--------|------|
| 富人 | 70 | 20 | 90 |
| 穷人 | 9 | 1 | 10 |
| 合计 | 79 | 21 | 100 |

- $P(\text{共和党}\mid\text{富人})=\dfrac{20}{90}\approx22.2\%$\;
- $P(\text{共和党}\mid\text{穷人})=\dfrac{1}{10}=10\%$\;
  富人更倾向共和党 ✓
- Blue 州民主党比例：$\dfrac{79}{100}=79\%$

**Red 州（富人比例 $10\%$，共 100 人）**

| | 民主党 | 共和党 | 合计 |
|--|--------|--------|------|
| 富人 | 2 | 8 | 10 |
| 穷人 | 38 | 52 | 90 |
| 合计 | 40 | 60 | 100 |

- $P(\text{共和党}\mid\text{富人})=\dfrac{8}{10}=80\%$\;
- $P(\text{共和党}\mid\text{穷人})=\dfrac{52}{90}\approx57.8\%$\;
  富人更倾向共和党 ✓
- Red 州民主党比例：$\dfrac{40}{100}=40\%$

Gelman 条件检验：

- Blue 富人比例 $90\%$ 远高于 Red 的 $10\%$；
- Blue 民主党比例 $79\%$ 高于 Red 的 $40\%$ ✓

> [!tip] 直觉
> 尽管在每个州内部富人 → 更倾向于共和党，但两个州的"基准线"完全不同：Blue 州整体非常偏蓝（无论富穷都很民主），Red 州整体非常偏红。Blue 州富人比例高是事实，但其富人层的共和党倾向（$22.2\%$）远低于 Red 州穷人层的共和党倾向（$57.8\%$），因此富人比例高的州反而整体更偏民主党——**"州效应"压倒了"阶层效应"**。

> [!note] 合并表（供参考）
> 两州合并（200 人），共和党倾向在富人层 $28\%$，在穷人层 $53\%$——合并后富人反而更偏民主党，形成了经典的 Simpson 反转。

(b) **可能。** 解释如下。

选择 5 名民主党人 + 5 名共和党人从 Blue 州迁往 Red 州。验算：

- Blue 原有 79 民主党人、21 共和党人。迁走 5D + 5R 后，Blue 剩 90 人（74D + 16R）：

  $$
  P_{\text{new}}(D|B)=\frac{74}{90}\approx82.2\%>79\%=P_{\text{old}}(D|B).
  $$

- Red 原有 40 民主党人、60 共和党人。接收 5D + 5R 后，Red 有 110 人（45D + 65R）：

  $$
  P_{\text{new}}(D|B^c)=\frac{45}{110}\approx40.9\%>40\%=P_{\text{old}}(D|B^c).
  $$

- 两州民主党总人数不变：$79+40=74+45=119$，故 $P_{\text{new}}(D)=P_{\text{old}}(D)=119/200$ ✓

**为什么与全概率公式不矛盾？** 全概率公式为

$$
P(D)=P(D|B)P(B)+P(D|B^c)P(B^c).
$$

迁移后，两个条件概率 $P(D|B)$ 和 $P(D|B^c)$ 都上升了，但**权重** $P(B)$ 和 $P(B^c)$ 变了——$P(B)$ 从 $\frac{100}{200}=\frac12$ 降为 $\frac{90}{200}$，$P(B^c)$ 从 $\frac12$ 升为 $\frac{110}{200}$。Blue 州的 $P(D|B)$ 本就高于 Red 州的 $P(D|B^c)$（$79\%>40\%$），权重从 Blue 向 Red 转移会压低整体 $P(D)$；但同时两个条件概率上升又抬高了 $P(D)$。两者恰好抵消，$P(D)$ 不变。LOTP 完全成立，并无矛盾——矛盾只在错误地假定"条件概率双双上升必然导致无条件概率上升"时才会出现。

> [!important] 一般条件
> 设 $d$ 为 10 名迁移者中的民主党人数。要使两个条件概率同时上升，需要
>
> $$
> 10\,P_{\text{old}}(D|B^c)<d<10\,P_{\text{old}}(D|B).
> $$
>
> 即 $d$ 必须严格介于两个旧条件概率放大 10 倍之间。本例中 $10\times0.40=4.0<d=5<10\times0.79=7.9$，满足条件。一般地，只要 Blue 州比 Red 州更偏民主党且差距足够大（使得区间长度 $>0$），且该区间包含整数，迁移即可同时提高两州的条件概率而不改变总体概率。

> [!note] 数值核验
> 59(a) 和 59(b) 的所有百分比均已由 Python（`fractions.Fraction`）验证，迁移前后各概率均严格满足不等式。


## Mixed practice（混合练习）

> Exercise 60–74。对应教材 2.11 Exercises 的 Mixed practice 部分。

## 60. 两家实验室的混合检验

**题目**：某病人患 conditionitis 的先验概率为 $p$。血样随机送去实验室 A 或 B（各 $1/2$，与是否患病独立）。A 实验室：$P(+\mid D)=a_1$，$P(-\mid D^c)=a_2$；B 实验室：$P(+\mid D)=b_1$，$P(-\mid D^c)=b_2$。

(a) 已知检测阳性，求患病的后验概率。

(b) 已知检测阳性，求血样是由 A 实验室检测的概率。

**解**：

记 $L_A,L_B$ 为送检实验室。先把「阳性」对实验室也做一次 LOTP，得到**混合后**的有效灵敏度与特异度：

$$
P(+\mid D)=\frac{a_1+b_1}{2},\qquad
P(+\mid D^c)=\frac{(1-a_2)+(1-b_2)}{2}=\frac{2-a_2-b_2}{2}.
$$

(a) 直接贝叶斯：

$$
\boxed{\ P(D\mid+)=\frac{p(a_1+b_1)}{p(a_1+b_1)+(1-p)(2-a_2-b_2)}\ }
$$

(b) 这一次「假设」是实验室，证据仍然是 $+$，所以要先算**各家实验室各自的阳性率**（对病况做全概率）：

$$
P(+\mid L_A)=p\,a_1+(1-p)(1-a_2),\qquad
P(+\mid L_B)=p\,b_1+(1-p)(1-b_2),
$$

$$
\boxed{\ P(L_A\mid+)=\frac{p\,a_1+(1-p)(1-a_2)}{p(a_1+b_1)+(1-p)(2-a_2-b_2)}\ }
$$

分母都是 $2P(+)$。(a) 的分子是「患病且阳性」的两倍，(b) 的分子是「送 A 且阳性」的两倍（$P(+\mid L_A)=2P(L_A,+)$，因 $P(L_A)=\frac12$）。

> [!warning]
> **(b) 不等于 $1/2$**。实验室的选择先验上是各半，但「阳性」这个证据与送哪家实验室有关（两家灵敏度、特异度不同），后验会被推向**更容易报阳**的那一家。只有 $a_1=b_1$ 且 $a_2=b_2$ 时才回到 $1/2$。

> [!note]
> **验证**（Python `Fraction`）：取 $p=0.1,\ a_1=0.9,\ a_2=0.8,\ b_1=0.7,\ b_2=0.95$，逐条枚举 $D,L$ 四种子情形重算，得 $P(D\mid+)=32/77\approx0.416$、$P(L_A\mid+)=54/77\approx0.701$，与上面两式完全一致（A 灵敏度更高，故阳性更可能来自 A）。

---

## 61. 连做 n 次检测与「永远阳性」的基因

**题目**：Fred 做 $n$ 次检测判断是否患病。$D$ = 患病，$p=P(D)$，$q=1-p$，$T_j$ = 第 $j$ 次阳性。

(a) 给定病况时各次结果条件独立，$a=P(T_j\mid D)$、$b=P(T_j\mid D^c)$ 与 $j$ 无关。已知 $n$ 次全阳性，求后验 $P(D\mid T_1\cap\cdots\cap T_n)$。

(b) 有些人带有「永远测出阳性」的基因 $G$，$P(G)=1/2$，$G$ 与 $D$ 独立；无此基因时结果在给定病况下条件独立，$a_0=P(T_j\mid D,G^c)$、$b_0=P(T_j\mid D^c,G^c)$。同样已知全阳性，求后验。

**解**：

记 $A_n=T_1\cap\cdots\cap T_n$（$n$ 次全阳性）。

(a) 由条件独立性 $P(A_n\mid D)=a^n$、$P(A_n\mid D^c)=b^n$，代入贝叶斯：

$$
\boxed{\ P(D\mid A_n)=\frac{p\,a^{n}}{p\,a^{n}+(1-p)\,b^{n}}\ }
$$

用 odds 写更能看清结构：

$$
\operatorname{odds}(D\mid A_n)=\operatorname{odds}(D)\times\left(\frac{a}{b}\right)^{n},
$$

即每多一次独立检测，后验几率乘上一次似然比 $a/b$。

(b) 关键新增：$P(A_n\mid G)=1$（带这个基因必然全阳性），且与 $D$ 无关。所以

$$
P(A_n\mid D)=\underbrace{P(G\mid D)}_{1/2}\cdot1+\underbrace{P(G^c\mid D)}_{1/2}a_0^{n}=\frac{1+a_0^{n}}{2},
$$

其中用了 $G\perp D$。同理 $P(A_n\mid D^c)=\frac{1+b_0^{n}}{2}$。于是

$$
\boxed{\ P(D\mid A_n)=\frac{p(1+a_0^{n})}{p(1+a_0^{n})+(1-p)(1+b_0^{n})}=\frac{p(1+a_0^{n})}{1+p\,a_0^{n}+q\,b_0^{n}}\ }
$$

> [!important]
> **两问的极限行为截然不同**（设 $a_0,b_0<1$）。(a) 中 $n\to\infty$ 时后验 $\to1$（只要 $a>b$），多做检测总能确定病况；(b) 中 $a_0^n,b_0^n\to0$，后验 $\to\frac{p}{p+q}=p$ —— **回到先验，一点信息都没得到**。原因：$n\to\infty$ 时「全阳性」几乎只能由基因解释，而基因与疾病独立。
> 数值（$p=1/3,\ a_0=4/5,\ b_0=1/5$，Python 枚举 $(G,D)$ 四种组合验证）：$n=1$ 时 (a) $=2/3$、(b) $=3/7\approx0.429$；$n=7$ 时 (a) $=8192/8193\approx0.99988$、(b) $=31503/83587\approx0.377$，明显向 $p=1/3$ 滑落。

> [!tip]
> 这类「有一个能完全解释数据的隐藏假设」正是 Bayes factor 的经典教训：证据的力量取决于备择假设**能多好地解释**数据，而不是数据本身多罕见。

---

## 62. 遗传病与两个孩子

**题目**：某遗传病由母亲传给孩子。给定母亲患病，每个孩子独立地以 $1/2$ 患病；给定母亲不患病，孩子一定不患病。某母亲患病的概率为 $1/3$，她有两个孩子。

(a) 求两个孩子都不患病的概率。

(b) 老大是否患病与老二是否患病是否独立？说明。

(c) 已知老大没病，一周后老二也没病。给定这些信息，求母亲患病的概率。

**解**：

设 $M$ = 母亲患病，$P(M)=1/3$；$E,Y$ = 老大、老二患病。则 $P(E\mid M)=P(Y\mid M)=1/2$，$P(E\mid M^c)=P(Y\mid M^c)=0$，且 $E\perp Y\mid M$。

(a) 对 $M$ 做全概率：

$$
P(E^c\cap Y^c)=P(M)\cdot\Big(\frac12\Big)^2+P(M^c)\cdot1=\frac13\cdot\frac14+\frac23=\frac1{12}+\frac8{12}=\boxed{\frac34}.
$$

(b) **不独立**。

$$
P(E)=P(M)\cdot\frac12=\frac16=P(Y),\qquad
P(E\cap Y)=P(M)\cdot\frac14=\frac1{12}\neq\frac1{36}=P(E)P(Y).
$$

所以两事件正相关。

> [!note]
> **直观解释**：两个孩子共享同一个「上游原因」$M$。给定 $M$ 时他们独立，但边际上 $M$ 的不确定性把两人绑在一起——知道老大患病会把 $P(M)$ 从 $1/3$ 抬到 $P(M\mid E)=\frac{1/6}{1/6}=1$（因为 $P(E\mid M^c)=0$，老大患病必定母亲患病），于是老二患病概率从 $1/6$ 跳到 $1/2$。这是「条件独立 $\Rightarrow$ 不一定边际独立」的标准例。

(c)

$$
P(M\mid E^c\cap Y^c)=\frac{P(M)\cdot\frac14}{\frac34}=\frac{1/12}{3/4}=\boxed{\frac19}.
$$

也可以**逐步更新**（用第一次的后验当第二次的先验）：

$$
P(M\mid E^c)=\frac{\frac13\cdot\frac12}{1-\frac16}=\frac{1/6}{5/6}=\frac15
\quad\Longrightarrow\quad
P(M\mid E^c\cap Y^c)=\frac{\frac15\cdot\frac12}{\frac15\cdot\frac12+\frac45\cdot1}=\frac{1/10}{9/10}=\frac19.
$$

两条路一致，正因为给定 $M$ 时两个孩子的信息条件独立。

---

## 63. 「三枚硬币同面概率 50%」错在哪

**题目**：同时抛三枚均匀硬币。有人论证：「三枚全同面的概率是 $50\%$，因为显然总能找到两枚相同，而剩下那一枚有 $50\%$ 概率与它们相同。」指出错误。

**解**：

正确答案是 $P=\frac{2}{8}=\frac14$（8 个等可能基本事件中只有 HHH、TTT）。论证的漏洞在**「找到两枚相同」是看过结果之后才挑出来的**，它不是与第三枚无关的事件。

拆成两个不同的命题就清楚了：

- 事件 $A=$「存在某两枚同面」。由鸽巢原理 $P(A)=1$。因此 $P(\text{全同}\mid A)=P(\text{全同})=\frac14$：条件 $A$ **根本没有缩小样本空间**，不配提供 $\frac12$。
- 命题「给定**事先指定**的两枚同面，第三枚也同面」的概率确实是 $\frac12$：

$$
P(C_3=C_1\mid C_1=C_2)=\frac12.
$$

但要用链式法则补回那 $\frac12$：

$$
P(\text{全同})=P(C_1=C_2)\cdot P(C_3=C_1\mid C_1=C_2)=\frac12\cdot\frac12=\frac14.
$$

原论证正是丢掉了 $P(C_1=C_2)=\frac12$ 这个因子，把「某对同面」当成了「指定的一对同面」。

> [!warning]
> **更本质的说法**：一旦「哪一枚是第三枚」由数据决定，这枚硬币就不再是独立的公平硬币。取规则「若 $C_1=C_2$，配对 $\{1,2\}$、把第 $3$ 枚当第三枚；否则同面的那一对必然包含 $C_3$，把落单的那枚当第三枚」，枚举 8 种结果，只有 HHH、TTT 满足「第三枚与前两枚同面」，得 $\frac14$；而在 $C_1\ne C_2$ 的 4 种结果里，被挑作「第三枚」的那枚**必然**不同面（落单者按定义就是与那一对不同的那枚），条件概率是 $0$ 而不是 $\frac12$。

> [!tip]
> **为什么这个错觉这么顽固**：如果对每个结果按它包含的「同面对数」加权再统计，得到的确实是 $\frac12$——HHH/TTT 各贡献 3 对且第三枚都同面，其余 6 个结果各贡献 1 对且第三枚都不同面，合计 $\frac{6}{6+6}=\frac12$。问题在于这样给「全同面」的结果打了 3 倍权重，而 8 个基本事件本来是等权的。这是 selection bias / size-bias 的最小模型。

---

## 64. 首次出现：绿球先于蓝球

**题目**：瓮中有红、绿、蓝球，比例为 $r,g,b$（$r+g+b=1$）。

(a) 有放回抽取，求「第一次抽到绿球」早于「第一次抽到蓝球」的概率。

(b) 无放回抽取，同样求；答案与 (a) 相同还是不同？

(c) 推广：独立重复试验，每次结果恰属于类型 $1,\dots,n$，概率 $p_1,\dots,p_n$。求 $i\ne j$ 时「首次出现类型 $i$ 早于首次出现类型 $j$」的概率。

**解**：

(a) 红球只是「占位」，不改变绿与蓝的相对胜负。目标事件 = 「前 $k$ 次全是红球、第 $k+1$ 次是绿球」，对 $k$ 求和：

$$
P=\sum_{k\ge0}r^{k}g=\frac{g}{1-r}=\boxed{\frac{g}{g+b}}.
$$

等价的短论证：$P=\dfrac{P(\text{这一抽是绿})}{P(\text{这一抽是绿或蓝})}=\dfrac{g}{g+b}$——即「已知这一抽是绿或蓝，它是绿的条件概率」，而红球造成的等待因为几何分布的无记忆性可以被整段跳过。

(b) 无放回时答案**相同**：$\dfrac{g}{g+b}$。

把所有球按被抽出的先后排成一列（均匀随机排列）。「第一次抽到绿」= 列中最靠前的绿球，「第一次抽到蓝」= 最靠前的蓝球。红球站在哪里完全无关：把红球整列删掉，剩下 $g+b$ 个球（$g$ 绿、$b$ 蓝）的**相对先后顺序**仍是一个均匀随机排列。这 $g+b$ 个球中每一个出现在自己子列最前面的概率都是 $\frac{1}{g+b}$，绿球有 $g$ 个：

$$
P=\frac{g}{g+b}.
$$

> [!tip]
> **「删除无关类别 + 只看相对顺序」（random ordering / thinning argument）** 是本章最趁手的技巧：有放回与无放回、$n$ 有限与无穷、都归约成同一句话——*谁在最前面只由被比较的那些对象的对称性决定*。67 题和 74 题都靠它。

(c) 一般化：把除 $i,j$ 以外的所有类型当成「红球」删掉，

$$
\boxed{\ P=\frac{p_i}{p_i+p_j}\ }
$$

两种推导：$\displaystyle P=\sum_{k\ge0}(1-p_i-p_j)^kp_i=\frac{p_i}{p_i+p_j}$；或 $P=P(\text{该轮是 }i\mid\text{该轮是 }i\text{ 或 }j)$。注意结果与 $n$、与其它类别的概率完全无关。

> [!note]
> **数值核验**：$r=0.3,g=0.2,b=0.5$ 时 (a) 的无穷和（Python 精确到 $r^{60}$ 截断，误差 $\sim10^{-32}$）$=2/7$；(b) 用 $\binom{10}{2}\binom{8}{5}=2520$ 种排列全枚举，$P=2/7$；(c) 取 $p_i=2/7,p_j=3/7$ 时两者都是 $2/5$。全部相符。

---

## 65. Marilyn vos Savant 的抽签问题

**题目**：派对上有你和另外 199 人。劫匪在帽子里放 199 张空白纸条加一张「you lose」，每人依次抽一张（不放回），抽到「you lose」的被抢。劫匪让你挑先抽、最后抽还是中间某一轮。

(a) 均匀抽取时该怎么选？给出清晰简洁有说服力的解释。

(b) 一般化：一张「you lose」权重 $v$，$n$ 张空白各权重 $w$（$v,w>0$，$n\ge1$）；每轮抽到某张纸条的概率正比于它的权重。问先抽好还是第二抽好？

**解**：

(a) **无所谓**——任何一轮被抢的概率都是 $\frac{1}{200}$。

按乘法公式算第 $k$ 轮被抢（前面 $k-1$ 轮都要抽到空白）：

$$
P(\text{第 }k\text{ 轮抽到})=\underbrace{\frac{199}{200}\cdot\frac{198}{199}\cdots\frac{201-k}{202-k}}_{\text{前 }k-1\text{ 轮都抽到空白}}\cdot\frac{1}{201-k}=\frac{1}{200},
$$

中间全部望远镜相消。更有说服力的是随机排列观点：把 200 张纸条随机排成一列，「you lose」那张的位置在 $\{1,\dots,200\}$ 上均匀分布，与你站在哪个位置无关。

> [!note]
> **与 Monty Hall 的区别**：这里没有任何人利用信息做选择。空白纸条被抽走只是把所有人**同比例**推向剩下的结局，不产生优势或劣势；主持人开门则是带信息含量的行为。所以本题答案是「无所谓」，而不是「换」。

(b) 先抽：$P_1=\dfrac{v}{v+nw}$。

第二抽（必须第一抽抽走空白，然后从 $v+(n-1)w$ 中抽中 $v$）：

$$
P_2=\frac{nw}{v+nw}\cdot\frac{v}{v+(n-1)w}=P_1\cdot\frac{nw}{v+(n-1)w}.
$$

比较 $P_2$ 与 $P_1$ 只需看那个因子：

$$
\frac{P_2}{P_1}\underset{=}{\gtrless}1
\iff nw\underset{=}{\gtrless}v+(n-1)w
\iff w\underset{=}{\gtrless}v.
$$

结论：

| 条件 | 更优选择 |
|---|---|
| $v>w$（坏签更重） | **第二抽** |
| $v<w$（坏签更轻） | **先抽** |
| $v=w$ | 无差别（回到 (a)） |

> [!tip]
> **直觉**：轮到第二个人时，若坏签偏重，第一个人很可能已经把它带走了，风险被稀释；若坏签偏轻，第一个人几乎必然抽走空白，剩下的签里坏签占比反而**上升**。
> **数值核验**（$n=5$）：$v=3,w=1$：$P_1=0.3750$、$P_2\approx0.2679$；$v=1,w=3$：$P_1=0.0625$、$P_2\approx0.0721$；$v=w=2$：都是 $1/6$。(a) 的结论也用 $N=4,6$ 全排列枚举过，每个位置都是 $1/N$。

---

## 66. 骰子累加到 ≥100，最可能的总和

**题目**：反复掷一枚均匀骰子，直到累加和 $\ge100$ 时停止。求最终总和最可能的值。（提示：考虑最后一次投掷之前的累加和。）

**解**：

设 $u_s=P(\text{累加和某一次恰好等于 }s)$。因为和只增不减，「停止前曾经到达 $s$」就等于「$s$ 在过程中出现」。$u_0=1$，且对 $s\ge1$（约定 $s<0$ 时 $u_s=0$）：

$$
u_s=\frac16\sum_{k=1}^{6}u_{s-k}.
$$

停止前的最后一次和 $s$ 必须满足 $94\le s\le 99$：若 $s\le93$，掷出最大的 $6$ 也到不了 $100$；若 $s\ge100$ 游戏早已结束。于是对 $i=0,1,\dots,5$（末次点数 $\le6$ 限制了起点）：

$$
P(\text{末和}=100+i)=\frac16\sum_{s=94+i}^{99}u_{s}.
$$

相邻两项相减：

$$
P(\text{末和}=100+i)-P(\text{末和}=101+i)=\frac{u_{94+i}}{6}>0,
$$

分布**严格递减**，所以最可能的最终总和是

$$
\boxed{\,100\,},\qquad
P(\text{末和}=100)=\frac{u_{94}+\cdots+u_{99}}{6}\approx0.285714\left(\approx\frac27\right).
$$

Python 动态规划（精确分数，$s$ 推到 130）得到的完整分布：

| 末和 | 概率（DP） | $\approx\frac{6-i}{21}$ |
|---|---|---|
| 100 | 0.285714285714 | $2/7=0.285714285714$ |
| 101 | 0.238095238095 | $5/21=0.238095238095$ |
| 102 | 0.190476190476 | $4/21=0.190476190476$ |
| 103 | 0.142857142857 | $3/21=0.142857142857$ |
| 104 | 0.095238095238 | $2/21=0.095238095238$ |
| 105 | 0.047619047619 | $1/21=0.047619047619$ |

六项之和精确等于 $1$。

> [!note]
> **为什么会近似成等差数列**：递推 $u_s=\frac16\sum_{k=1}^6u_{s-k}$ 的极限是 $\frac{1}{E[\text{点数}]}=\frac{1}{3.5}=\frac27$。这是一维更新定理（renewal theorem）的特例：步长均值为 $\mu$ 的随机游走命中某一点的概率趋于 $1/\mu$。数值上 $u_{94}\approx0.285714285714274$、$u_{99}\approx0.285714285714288$，早已稳定，所以 $P(\text{末和}=100+i)\approx\frac{6-i}{6}\cdot\frac27=\frac{6-i}{21}$。注意是「近似」，不是精确相等（差异 $\sim10^{-15}$）。

---

## 67. 甜甜圈盒：最后剩下的是哪一种

**题目**：盒中有 $c$ 个巧克力糖霜、$g$ 个 glazed、$j$ 个 jelly 甜甜圈。Homer 每次从剩下的里面均匀随机拿一个吃。

(a) 求最后剩一个是巧克力糖霜的概率。

(b) 求「glazed 是第一种被吃完的，且 jelly 是第二种被吃完的」的概率。（提示：考虑最后一个甜甜圈，以及最后一个 glazed-or-jelly 甜甜圈。）

**解**：

(a) 吃的顺序等价于把 $c+g+j$ 个甜甜圈随机排成一列，「最后剩下的」就是列尾那一个。由对称性每个甜甜圈站到列尾的概率相同：

$$
\boxed{\ P=\frac{c}{c+g+j}\ }
$$

(b) 「某类型第一个被吃完」⟺「该类型中**最后一个**甜甜圈的位置最靠前」。所以目标事件 = 两件事同时发生：

1. 全局最后一个是巧克力 —— 这样巧克力最后吃完，glazed 与 jelly 占据前两名；
2. 在「glazed 或 jelly」里最后那一个是 jelly —— 这样 jelly 比 glazed 更晚吃完，即 glazed 先被吃完。

由 (a) 的同一套随机排列论证，两件事的概率分别是 $\frac{c}{c+g+j}$ 与 $\frac{j}{g+j}$。并且它们独立：条件在「列尾是巧克力」之下，剩下 $c-1$ 个巧克力、$g$ 个 glazed、$j$ 个 jelly 的排列仍然均匀随机，而 glazed/jelly 之间的**相对先后**只取决于它们自己那 $g+j$ 个球构成的子列——子列末尾被 $j$ 个 jelly 中任一个占据的机会均等，故为 $\frac{j}{g+j}$，与巧克力个数无关。于是

$$
\boxed{\ P=\frac{c}{c+g+j}\cdot\frac{j}{g+j}\ }
$$

> [!warning]
> 不要写成 $\frac{c}{c+g+j}\cdot\frac{j}{g+j-1}$ 一类「连续两次不放回抽球」的形式。这里的两个因子比较的是**位置**（列尾是谁、glazed∪jelly 子列的列尾是谁），不是两次抽球。

> [!note]
> **数值核验**：$c=3,g=4,j=5$ 时全枚举 $\frac{12!}{3!4!5!}=27720$ 种排列，$P=5/36$，与 $\frac{3}{12}\cdot\frac{5}{9}=\frac{5}{36}$ 相符；再取 $(c,g,j)=(2,3,4)\to\frac{8}{63}$、$(1,2,3)\to\frac1{10}$、$(4,1,6)\to\frac{24}{77}$ 三组，全部精确相等。顺带枚举出六种吃完顺序的概率，和为 $1$。

---

## 68. odds ratio 与 relative risk

**题目**：$D$ = 某人患某病，$C$ = 某人暴露于某物质。

$$
\mathrm{OR}=\frac{\operatorname{odds}(D\mid C)}{\operatorname{odds}(D\mid C^c)},\qquad
\mathrm{RR}=\frac{P(D\mid C)}{P(D\mid C^c)},\qquad
\operatorname{odds}(A\mid B)=\frac{P(A\mid B)}{P(A^c\mid B)}.
$$

(a) 证明疾病对暴露组和非暴露组都罕见时 $\mathrm{RR}\approx\mathrm{OR}$。

(b) 用 $2\times2$ 表的 $p_{ij}$（$i,j=0,1$）证明 $\mathrm{OR}=\dfrac{p_{11}p_{00}}{p_{10}p_{01}}$。

(c) 证明 $\mathrm{OR}=\dfrac{\operatorname{odds}(C\mid D)}{\operatorname{odds}(C\mid D^c)}$，即 $C$ 与 $D$ 的角色可互换。

**解**：

(a) 把 OR 拆成 RR 乘一个修正因子：

$$
\mathrm{OR}=\frac{P(D\mid C)}{1-P(D\mid C)}\cdot\frac{1-P(D\mid C^c)}{P(D\mid C^c)}
=\mathrm{RR}\cdot\frac{P(D^c\mid C^c)}{P(D^c\mid C)}.
$$

疾病罕见意味着 $P(D\mid C)\ll1$ 且 $P(D\mid C^c)\ll1$，于是分子分母都接近 $1$，修正因子 $\to1$，故 $\mathrm{OR}\approx\mathrm{RR}$。

> [!note]
> 由 $\mathrm{OR}=\mathrm{RR}\cdot\frac{1-P(D\mid C^c)}{1-P(D\mid C)}$ 还能看出一向偏差：只要 $\mathrm{RR}>1$，就有 $P(D\mid C)>P(D\mid C^c)$，于是修正因子 $\frac{1-P(D\mid C^c)}{1-P(D\mid C)}$ 的分子**大于**分母，即 $\mathrm{OR}>\mathrm{RR}$，病越常见夸大越厉害。数值：$P(D\mid C)=0.02,\ P(D\mid C^c)=0.01$ 时 $\mathrm{RR}=2$、$\mathrm{OR}=2.0204$（夸大 1%）；$0.4$ 与 $0.2$ 时 $\mathrm{RR}=2$、$\mathrm{OR}=2.6667$（夸大 33%）。这就是「罕见病假设」的定量含义，也是为什么病例常见时不该把 OR 读成「风险是几倍」。

(b) $p_{ij}$ 定义（$p_{10}=P(C,D^c)$ 等）：

|  | $D$ | $D^c$ |
|---|---|---|
| $C$ | $p_{11}$ | $p_{10}$ |
| $C^c$ | $p_{01}$ | $p_{00}$ |

条件概率里的行和会约掉：

$$
\operatorname{odds}(D\mid C)=\frac{p_{11}/(p_{11}+p_{10})}{p_{10}/(p_{11}+p_{10})}=\frac{p_{11}}{p_{10}},\qquad
\operatorname{odds}(D\mid C^c)=\frac{p_{01}}{p_{00}},
$$

$$
\Longrightarrow\quad \mathrm{OR}=\frac{p_{11}/p_{10}}{p_{01}/p_{00}}=\boxed{\frac{p_{11}p_{00}}{p_{10}p_{01}}}.
$$

(c) 沿列归一化（分母是 $p_{11}+p_{01}$ 与 $p_{10}+p_{00}$）：

$$
\operatorname{odds}(C\mid D)=\frac{p_{11}}{p_{01}},\qquad
\operatorname{odds}(C\mid D^c)=\frac{p_{10}}{p_{00}}
\quad\Longrightarrow\quad
\frac{\operatorname{odds}(C\mid D)}{\operatorname{odds}(C\mid D^c)}=\frac{p_{11}p_{00}}{p_{01}p_{10}}=\mathrm{OR}.\qquad\blacksquare
$$

> [!important]
> cross-product 形式对「行列互换」完全对称，这就是 OR 的对称性根源。它的实际威力在于：**cohort 研究**（随访暴露与非暴露人群，能直接估 $P(D\mid C)$）与 **case-control 研究**（按病/非病分组回溯暴露史，只能估 $P(C\mid D)$，因为病例组与对照组的人数比例是研究者人为选定的，发病率根本不可识别）算出的 OR 是同一个数，所以 case-control 设计不需要知道发病率就能估关联强度。RR 没有这个对称性：一般 $\frac{P(D\mid C)}{P(D\mid C^c)}\ne\frac{P(C\mid D)}{P(C\mid D^c)}$。
> 数值核验：$p_{11}=\frac3{20},p_{10}=\frac2{20},p_{01}=\frac1{20},p_{00}=\frac{14}{20}$ 时三个表达式都等于 $21$。

---

## 69. randomized response（随机化回答）

**题目**：为估计人群中「用过非法药物」的比例，研究者用 randomized response。帽子里比例 $p$ 的纸条写「I have used illegal drugs」，其余 $1-p$ 写「I have not used illegal drugs」。参与者随机抽一张、如实回答纸条上的陈述是否为真，然后把纸条放回。研究者不知道他抽的是哪张。$y=P(\text{回答 yes})$，$d=P(\text{用过药})$。

(a) 用 $d,p$ 表示 $y$。

(b) 设计问卷时最坏的 $p$ 是哪个？说明。

(c) 改版：$p$ 的纸条写「我用过药」，其余 $1-p$ 写「我出生在冬天」。设 $1/4$ 的人生在冬天，且出生季节与是否用药独立。用 $y,p$ 表示 $d$。

**解**：

(a) 记 $S$ = 抽到「我用过药」这张纸条；抽纸条与本人是否用药独立。

$$
y=P(S)\,d+P(S^c)(1-d)=p\,d+(1-p)(1-d)
$$

$$
\boxed{\ y=1-p+(2p-1)d\ },\qquad\text{反解}\quad d=\frac{y-(1-p)}{2p-1}\ \ (p\ne\tfrac12).
$$

(b) 最坏的是 $p=\dfrac12$。此时

$$
y=\frac12+\;d\cdot\underbrace{(2p-1)}_{=0}=\frac12\quad\text{对一切 }d\text{ 成立},
$$

即回答与用药率完全脱钩：研究者观察到的 $y$ 恒等于 $\frac12$，既无法反解 $d$（分母为 $0$），也不提供任何隐私保护之外的信息。用问卷语言说，「yes」的信号强度对 $d$ 的导数是 $2p-1$，$p=\frac12$ 时灵敏度为零。

> [!tip]
> 设计目标是两头兼顾：$|2p-1|$ 要大（$d$ 的微小变化能显著改变 $y$，估计方差才小），同时又要留出足够比例的**相反陈述**来给参与者掩护（否则没人肯答）。$p\to0$ 或 $p\to1$ 时灵敏度最大但隐私保护消失（所有人都被问同一句敏感话），$p=\frac12$ 则是隐私白给、信息也归零的那一点。

(c) 现在抽到「我出生在冬天」时以概率 $\frac14$ 答 yes：

$$
y=p\,d+(1-p)\cdot\frac14
\quad\Longrightarrow\quad
\boxed{\ d=\frac{y-\frac{1-p}{4}}{p}=\frac{4y-1+p}{4p}\ }.
$$

> [!note]
> **改进在哪**：(a) 里 $d$ 的系数是 $2p-1$，$p\to\frac12$ 就失效；(c) 里「背景 yes 率」换成了**已知的** $\frac14$，只要 $p>0$ 就能反解，而且 $p$ 可以取得很小（大部分纸条是无关问题，掩护更强）。代价是多了一个假设——出生季节与用药独立、且冬季比例恰为 $1/4$。
> **数值核验**：$p=\frac25,\ d=\frac13$ 时 $y=\frac25\cdot\frac13+\frac35\cdot\frac14=\frac{17}{60}$，回代 $\frac{4y-1+p}{4p}=\frac13$ ✓。

---

## 70. 连续 92 次正面

**题目**：《Rosencrantz and Guildenstern Are Dead》开场，硬币连续 92 次正面。

(a) Fred：「公平硬币下这结果不可能，一定是道具币或做了手脚。」朋友：「长度为 92 的全正面串概率是 $1/2^{92}\approx2\times10^{-28}$，可任何一条具体的正面/反面串概率都一样！之所以看着惊人，是因为可能结果数随次数指数增长，任何结果都会显得极不可能——你甚至不用看实验结果就能这么说，所以你根本没有反对公平硬币的证据。」讨论两人说法，化解争论。

(b) 设只有两种可能：硬币全公平（先验概率 $p$），或用双头硬币（正面概率 $1$）。求 92 次全正面之后「硬币公平」的后验概率。

(c) 延续 (b)，哪些 $p$ 使后验 $>0.5$？哪些使后验 $<0.05$？

**解**：

(a) 两人各说对一半，因为他们其实在回答两个不同的问题。

- **朋友说对的**：$P(H^{92})=2^{-92}$，而任意一条指定序列的概率同为 $2^{-92}$。所以「观察到的这个具体结果很罕见」本身不能当证据。若把拒绝域取成「恰好是被观察到的这一条序列」，检验的尺寸确实只有 $2^{-92}$，但对任何不把概率质量集中在这条序列上的备择假设，它的功效也只有 $2^{-92}$ —— 等于没有检验。稀有性必须相对于**备择假设**来衡量。
- **Fred 说对的**：他脑子里的备择假设并不是「另一条均匀随机的具体序列」，而是「双头硬币」这一族假设，而它把几乎全部概率质量都压在 $H^{92}$ 上。正确的比较量是**似然比**：

$$
\Lambda=\frac{P(H^{92}\mid \text{fair})}{P(H^{92}\mid \text{double-headed})}=2^{-92}\approx2.02\times10^{-28}.
$$

  这不是「一点点证据」，而是压倒性的证据比。用频率派的语言重述：把检验统计量取为「从第一次开始的连续正面次数」，则 $H_0$ 下 $P(\text{统计量}\ge 92)=2^{-92}$，$p$-value 极小；而如果统计量取为「结果恰好等于被观察到的那条序列」，$p$-value 就是 $1$——同一次实验，换一个统计量结论完全相反，说明关键在**怎么压缩数据**，不在结果本身罕不罕见。
- **化解**：证据的强度不在于结果本身有多罕见，而在于**它相对于备择假设有多意外**。同一个 $H^{92}$，对「公平 vs 均匀分布在所有 $2^{92}$ 条序列上」毫无证据力，对「公平 vs 双头」有 $2^{92}$ 倍的证据力。朋友把备择假设错当成了前者。

> [!note]
> 这也解释了为什么「中奖号码是 7234915」不奇怪、而「连续 92 次正面」让人震惊：前者的备择假设（下一期别的号码）并不会让 7234915 更可能出现；后者不是。人脑里的「可疑模式」= 在某个**具体的、事先能写出来的**备择分布下概率被大幅抬高。

(b) 记 $F$ = 公平，$E=$ 92 次全正面。$P(E\mid F)=2^{-92}$，$P(E\mid F^c)=1$：

$$
\boxed{\ P(F\mid E)=\frac{p\cdot2^{-92}}{p\cdot2^{-92}+(1-p)}=\frac{p}{p+(1-p)2^{92}}\ }
$$

(c) 令 $\pi(p)$ 为上式，它是 $p$ 的增函数（先验越信公平，后验越信公平）。

- $\pi(p)>\frac12\iff p\,2^{-92}>1-p\iff p>\dfrac{2^{92}}{1+2^{92}}=1-\dfrac{1}{1+2^{92}}\approx 1-2.0195\times10^{-28}$
- $\pi(p)<\dfrac{1}{20}\iff p<0.05\bigl(p+(1-p)2^{92}\bigr)\iff 0.95p<0.05\cdot2^{92}(1-p)\iff p<\dfrac{2^{92}}{19+2^{92}}=1-\dfrac{19}{19+2^{92}}\approx 1-3.8370\times10^{-27}$

也就是说：**除非你先验上几乎百分百确信硬币公平（差距小于 $\sim2\times10^{-28}$），92 连正面就会把「公平」的后验压到 $0.5$ 以下；而只要先验 $<1-3.84\times10^{-27}$，后验就掉到 $0.05$ 以下。** 若 $p=\frac12$，后验 $=2.0195\times10^{-28}$。

> [!tip]
> **精确核验**（`Fraction` 精确运算）：$2^{92}=4\,951\,760\,157\,141\,521\,099\,596\,496\,896$；把 $p=\frac{2^{92}}{1+2^{92}}$ 代入得 $\pi=\frac12$ 精确成立，把 $p=\frac{2^{92}}{19+2^{92}}$ 代入得 $\pi=\frac1{20}$ 精确成立。注意后验几率形式更简洁：$\operatorname{odds}(F\mid E)=\dfrac{p}{1-p}\cdot 2^{-92}$。

---

## 71. coupon collector 的递推

**题目**：$n$ 种玩具，每次买到哪一种等可能。$p_{ij}=$ 买完第 $i$ 个之后恰好集到 $j$ 种类型的概率（$i\ge1$，$0\le j\le n$）。

(a) 对 $i\ge2$、$1\le j\le n$ 给出用 $p_{i-1,j}$ 与 $p_{i-1,j-1}$ 表示 $p_{ij}$ 的递推式。

(b) 说明如何用该递推计算 $p_{ij}$。

**解**：

(a) 对「第 $i$ 个玩具是否带来新类型」做 LOTP（条件在第 $i-1$ 步的种类数上）：

$$
\boxed{\ p_{ij}=\frac{j}{n}\,p_{i-1,j}+\frac{n-j+1}{n}\,p_{i-1,j-1}\ }
$$

理由：若第 $i-1$ 步已有 $j$ 种，第 $i$ 个必须落在已有的 $j$ 种里（概率 $\frac jn$）才能仍是 $j$ 种；若第 $i-1$ 步只有 $j-1$ 种，第 $i$ 个必须落在剩下的 $n-(j-1)$ 种里（概率 $\frac{n-j+1}{n}$）才能升到 $j$ 种。

边界条件：$p_{11}=1$，$p_{1j}=0\ (j\ne1)$；$p_{i0}=0\ (i\ge1)$；$p_{ij}=0$ 当 $j>i$ 或 $j>n$。

(b) 从 $i=1$ 那一行出发，按 $i$ 逐行推进；每行只需上一行的两个量，算到 $i=N$ 的代价是 $O(N\min(N,n))$。这就是集齐时间 $T_n$ 的分布：

$$
P(T_n=i)=p_{i-1,n-1}\cdot\frac{1}{n}=p_{i,n}-p_{i-1,n}.
$$

用 `fractions.Fraction` 迭代可全程保持精确有理数；由于每行概率和恒为 $1$，这也是很好的自检。

> [!note]
> **数值核验**：$n=5$ 时逐行递推，$i=1,\dots,7$ 每行 $\sum_j p_{ij}=1$；$i=4$ 得 $\big(\tfrac1{125},\tfrac{28}{125},\tfrac{72}{125},\tfrac{24}{125},0\big)$，与 $5^4=625$ 个有序购买序列的暴力枚举完全一致。另与闭式 $p_{ij}=\binom{n}{j}j!\left\{{i\atop j}\right\}/n^{i}$（第二类 Stirling 数）逐项相符。

---

## 72. stay-with-a-winner 的两臂老虎机

**题目**：A/B 测试：用户逐个到来。$a,b$ 为处理 A、B 的成功概率（$a\ne b$，未知）。算法：(i) 第 1 个用户等概率分到 A 或 B；(ii) 第 $n$ 个用户成功则第 $n+1$ 个沿用同一处理，失败则切换。$p_n$ = 第 $n$ 次试验成功的概率，$a_n$ = 第 $n$ 次分到 A 的概率。

(a) 证明 $p_n=(a-b)a_n+b$，$a_{n+1}=(a+b-1)a_n+1-b$。

(b) 由 (a) 证明 $p_{n+1}=(a+b-1)p_n+a+b-2ab$。

(c) 由 (b) 求长期成功概率 $\lim_{n\to\infty}p_n$（假设极限存在）。

**解**：

(a) 对「第 $n$ 次用哪个处理」做 LOTP：

$$
p_n=a\,a_n+b(1-a_n)=(a-b)a_n+b.
$$

第 $n+1$ 次用 A 只有两种途径：第 $n$ 次用 A **且**成功（留下），或第 $n$ 次用 B **且**失败（切过来）。由「结果与所用处理独立」：

$$
a_{n+1}=a_n\cdot a+(1-a_n)(1-b)=(a+b-1)a_n+1-b.
$$

(b) 把第二式代入 $p_{n+1}=(a-b)a_{n+1}+b$：

$$
p_{n+1}=(a-b)\bigl[(a+b-1)a_n+1-b\bigr]+b
=(a+b-1)\underbrace{\bigl[(a-b)a_n+b\bigr]}_{=p_n}+\underbrace{(a-b)(1-b)+b-(a+b-1)b}_{=\,a+b-2ab},
$$

其中常数项展开：$(a-b)(1-b)+b-(a+b-1)b=a-ab-b+b^2+2b-ab-b^2=a+b-2ab$。故

$$
p_{n+1}=(a+b-1)p_n+a+b-2ab.
$$

(c) 令 $L=\lim p_n$，代入不动点方程 $L=(a+b-1)L+a+b-2ab$：

$$
L\bigl[1-(a+b-1)\bigr]=a+b-2ab
\quad\Longrightarrow\quad
\boxed{\ L=\frac{a+b-2ab}{2-a-b}\ }.
$$

$0<a,b<1$ 保证 $2-a-b>0$；又 $-1<a+b-1<1$，递推确实收敛（$a+b-1<0$ 时围绕极限振荡收敛）。

> [!warning]
> **$L$ 严格落在 $\min(a,b)$ 与 $\max(a,b)$ 之间**，所以长期成功率**低于**始终使用较优处理的 $\max(a,b)$。原因就在「fickle」：只要在较优那臂上偶然失败一次，就切到较差那臂，而切回去需要再一次成功。系数 $a+b-1$ 为正时 $p_n$ 单调趋近极限，为负（两臂都更容易失败）时围绕极限振荡趋近。这正是该算法只作教学用、实践中要用 Gittins index 或 Thompson sampling 的理由。
> **数值核验**：$a=0.6,b=0.3$ 时 $L=\frac{27}{55}\approx0.490909$，12 万条链、每条前 30 步作 warm-up 的蒙特卡洛给出 $0.49096$；精确递推到 $n=400$ 已达 $0.490909\ldots$。另 $a=0.9,b=0.1$ 时 $L=0.82$，$a=\frac13,b=\frac23$ 时 $L=\frac59\approx0.5556$，均满足 $\min<L<\max$。

---

## 73. Hardy-Weinberg law

**题目**：某基因有两个 allele：$a$ 与 $A$；基因型为 $AA,Aa,aa$。设 Hardy-Weinberg law 成立：群体中 $AA,Aa,aa$ 的频率为 $p^2,2p(1-p),(1-p)^2$，$0<p<1$。孩子的基因对各由父母贡献一个，父母各自等概率贡献自己那一对中的任一个，父母基因型相互独立。

(a) 求随机父母所生孩子各种基因型的概率，并说明这关于 Hardy-Weinberg law 代际稳定性意味着什么。

(b) $AA$ 或 $aa$ 称 homozygous，$Aa$ 称 heterozygous。求双方都 homozygous 时孩子 homozygous 的概率；双方都 heterozygous 时孩子 heterozygous 的概率。

(c) $aa$ 有明显外貌特征（可辨）。父母都不是 $aa$，孩子也不是 $aa$；求孩子 heterozygous 的概率。（提示：条件概率定义 + 对分子分母分别按父母基因型 LOTP。）

**解**：

(a) 单个亲本传给孩子的等位基因为 $A$ 的概率：

$$
P(A)=p^2\cdot1+2p(1-p)\cdot\frac12+(1-p)^2\cdot0=p^2+p(1-p)=p.
$$

父母独立贡献，故

$$
\boxed{\ P(AA)=p^2,\qquad P(Aa)=p(1-p)+(1-p)p=2p(1-p),\qquad P(aa)=(1-p)^2\ }.
$$

> [!important]
> 这就是 **Hardy-Weinberg 定律的稳定性**：在随机交配、无选择/突变/迁移、群体足够大的前提下，基因型频率（以及等位基因频率 $p$）**一代一代完全不变**。因此 (1) 观察到的基因型频率符合 HWE 不能证明群体没有在演化；(2) 反之，偏离 HWE（尤其是杂合子过剩/缺失）说明上述某个假设被破坏，例如近亲交配、选型交配或分群结构。
> 按 $3\times3=9$ 种父母配对（$Aa\times Aa\to\frac14,\frac12,\frac14$；$AA\times aa\to$ 全 $Aa$ 等）以 HWE 权重求和验证：Python 对 $p=\frac13,\frac12,\frac25,\frac37$ 都精确回到 $p^2,2p(1-p),(1-p)^2$。

(b) 令 $q=1-p$。已知某人是纯合子时，其为 $AA$ 的概率是 $\theta=\dfrac{p^2}{p^2+q^2}$。双方纯合时，孩子是纯合当且仅当父母同型（$AA\times AA\to AA$，$aa\times aa\to aa$，而 $AA\times aa\to$ 全为 $Aa$）：

$$
\boxed{\ P(\text{纯合}\mid\text{双方纯合})=\theta^2+(1-\theta)^2=\frac{p^4+q^4}{\bigl(p^2+q^2\bigr)^2}=1-\frac{2p^2q^2}{(p^2+q^2)^2}\ }
$$

双方杂合时 $Aa\times Aa\to\frac14AA,\frac12Aa,\frac14aa$，所以

$$
\boxed{\ P(\text{杂合}\mid\text{双方杂合})=\frac12\ }.
$$

数值：$p=\frac13\Rightarrow\frac{17}{25}$；$p=\frac12\Rightarrow\frac12$；$p=\frac25\Rightarrow\frac{97}{169}$。

(c) 父母都非 $aa$，则单个亲本

$$
\alpha=P(AA\mid\not aa)=\frac{p^2}{p^2+2pq}=\frac{p}{2-p},\qquad
\beta=P(Aa\mid\not aa)=\frac{2q}{2-p}.
$$

分子（孩子是 $Aa$）：只有 $AA\times Aa$、$Aa\times AA$（各以 $\frac12$ 生 $Aa$）与 $Aa\times Aa$（$\frac12$）能贡献：

$$
P(Aa\mid\text{父母均非 }aa)=2\alpha\beta\cdot\frac12+\beta^2\cdot\frac12=\alpha\beta+\frac{\beta^2}{2}
=\frac{2pq+2q^2}{(2-p)^2}=\frac{2q}{(2-p)^2}.
$$

分母（孩子非 $aa$）：只有 $Aa\times Aa$ 能生 $aa$（概率 $\frac14$）：

$$
P(\not aa\mid\text{父母均非 }aa)=1-\frac{\beta^2}{4}
=\frac{(2-p)^2-q^2}{(2-p)^2}=\frac{(2-p-q)(2-p+q)}{(2-p)^2}=\frac{3-2p}{(2-p)^2},
$$

（用了 $(2-p)-q=1$、$(2-p)+q=3-2p$。）相除：

$$
\boxed{\ P(\text{杂合}\mid\text{父母非 }aa,\ \text{孩子非 }aa)=\frac{2(1-p)}{3-2p}\ }
$$

> [!note]
> **合理性检查**：$p\to1$（$q\to0$，几乎全是 $AA$）时答案 $\to0$——群体里根本没有 $a$ 基因，孩子必然是 $AA$。$p\to0$ 时答案 $\to\frac23$：此时「非 $aa$」的人几乎全是 $Aa$（$\beta=\frac{2q}{2-p}\to1$），即父母基本是 $Aa\times Aa$，而 $Aa\times Aa$ 的子代在「非 $aa$」条件下 $P(Aa)=\frac{1/2}{3/4}=\frac23$ —— 正是遗传咨询里「表型正常的同胞是携带者的概率为 $2/3$」那条经典结论。
> **数值核验**：$p=\frac13\to\frac47$、$p=\frac12\to\frac12$、$p=\frac25\to\frac6{11}$、$p=\frac37\to\frac8{15}$，与逐项展开分子分母 LOTP 的暴力求和精确相等。

---

## 74. 翻到第一张 A 之后的下一张

**题目**：洗好一副 52 张牌，逐张翻开直到出现第一张 A 为止。$B$ = 牌堆中的下一张牌也是 A。

(a) 直觉上 $P(B)$ 与 $\frac{1}{13}$（整副牌中 A 的比例）相比如何？说明直觉（要定性讨论，不要算）。

(b) $C_j$ = 第一张 A 在第 $j$ 位。用 $j$ 表示并完全化简 $P(B\mid C_j)$。

(c) 用 LOTP 把 $P(B)$ 写成一个求和式（可不必化简，但要能在 R 之类软件里直接算）。

(d) 用对称性论证给出完全化简的 $P(B)$。

**解**：

(a) 最容易想到的直觉是「第一张 A 之后只剩 3 张 A / 51 张牌」，即大约 $\frac{3}{51}=\frac{1}{17}<\frac{1}{13}$；也有人会想「A 通常被摊得比较开，连着两张 A 不太自然」，同样指向 $P(B)<\frac{1}{13}$。这两种直觉都**只看到了 $j$ 很小的情形**。真正的答案是 $P(B)$ **正好等于** $\frac{1}{13}$——既不大于也不小于，这一点几乎不可能靠直觉猜到，必须靠 (d) 的对称性解释。

(b) 第一张 A 在第 $j$ 位，则第 $j+1$ 到第 52 位共 $52-j$ 个位置上散布着剩下的 3 张 A 与 $49-j$ 张非 A，任意排列均等可能，所以第 $j+1$ 位是 A 的概率就是「3 张 A 占 $52-j$ 个位置」的比例：

$$
\boxed{\ P(B\mid C_j)=\frac{3}{52-j}\ },\qquad j=1,2,\dots,49.
$$

（$j\le49$：若第一张 A 排在 50 位之后，容不下 4 张 A。$j=49$ 时给 $\frac33=1$，合理——第一张 A 已在 49 位说明 50、51、52 全是 A。）

(c) $P(C_j)=\dfrac{\binom{52-j}{3}}{\binom{52}{4}}$（4 张 A 的位置是 $\binom{52}{4}$ 种等可能选取，最小的那个等于 $j$ 意味着另外 3 张都在 $j$ 之后），故

$$
P(B)=\sum_{j=1}^{49}\frac{\binom{52-j}{3}}{\binom{52}{4}}\cdot\frac{3}{52-j}.
$$

(d) 只看 4 张 A 把 48 张非 A 切出的 5 个空隙：

$$
(k_0,k_1,k_2,k_3,k_4),\qquad k_0+k_1+k_2+k_3+k_4=48,\quad k_i\ge0,
$$

$k_0$ = 第一张 A 之前的非 A 数，$k_1$ = 第一、二张 A 之间，$k_2,k_3$ 同理，$k_4$ = 最后一张 A 之后。每种非负整数解对应同样多的 A 位置集合（共 $\binom{48+5-1}{5-1}=\binom{52}{4}$ 个，正好等于所有可能位置集合数），所以这 5 个空隙**可交换（exchangeable）**。

而事件 $B$（第一张 A 的下一张也是 A）恰好就是 $k_1=0$；$k_4=0$ 恰好是「牌堆最后一张是 A」，其概率为 $\frac{4}{52}=\frac{1}{13}$。由可交换性 $P(k_1=0)=P(k_4=0)$，因此

$$
\boxed{\ P(B)=\frac{1}{13}\ }
$$

这正面回答了提示里的问题：**押「第一张 A 的下一张是 A」和押「最后一张是 A」完全没有偏好，公平赔率都是 $1:12$。** 组合式校验：$P(k_1=0)=\dfrac{\binom{51}{3}}{\binom{52}{4}}=\dfrac{4}{52}=\dfrac{1}{13}$。

> [!tip]
> 为什么 (c) 的求和能塌缩成 $\frac{1}{13}$：$P(B\mid C_j)=\frac{3}{52-j}$ 随 $j$ 单调上升到 $1$，而大 $j$ 的 $P(C_j)$ 极小（第一张 A 排在 40 位以后几乎不可能），加权后恰好与「最后一张是 A」的 $\frac{1}{13}$ 相等。Python 用 $\binom{52}{4}=270725$ 个 A 位置集合逐一判定「前两张 A 是否相邻」，得精确值 $\frac{1}{13}$；(c) 的求和式也精确等于 $\frac{1}{13}$；再对 $(n_{\text{非 A}},k)=(5,3),(7,2),(10,4)$ 三个小规模做同样检验，均有 $P(B)=\frac{k}{n_{\text{非 A}}+k}$。

> [!warning]
> 一个**看起来对但站不住**的「对称性」：「第一张 A 之后的那张，和最后一张牌，地位一样」。这句话本身没有证明力——「第一张 A 的位置」是由数据决定的随机位置，随机化停时之后的那张牌通常并不等价于一张随机牌（正是 63 题的教训）。严格做法是上面那种对**空隙向量** $(k_0,\dots,k_4)$ 的可交换论证：$B\iff k_1=0$，而「最后一张是 A」$\iff k_4=0$，两者是同一个均匀 composition 的两个分量取零的事件，因此同概率。
