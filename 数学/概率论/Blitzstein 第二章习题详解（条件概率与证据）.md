---
tags: [概率论, Blitzstein, 习题详解, 条件概率]
科目: 概率论
类型: 习题详解
来源: "[[Blitzstein 第二章习题详解]]"
created: 2026-12-14
updated: 2026-12-14
---

# Blitzstein 第二章习题详解（条件概率与证据）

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

**(a)** 记 $E$ 为"凶手具有该罕见血型且 A 匹配"。$P(E\mid A\text{ guilty})=1$（A 匹配；若 A 是凶手，凶手= A → 必匹配）。$P(E\mid B\text{ guilty})=0.1$（B 匹配的概率）。故

$$
P(A\text{ guilty}\mid E)=\frac{\frac12\cdot1}{\frac12\cdot1+\frac12\cdot0.1}
=\frac{1}{1.1}=\frac{10}{11}\approx0.9091.
$$

**(b)** 用全概率，按谁是有罪者分解：

$$
\begin{aligned}
P(B\text{ 匹配}\mid E)
&=P(B\text{ 匹配}\mid E,A\text{ guilty})\,P(A\text{ guilty}\mid E)\\
&\quad+P(B\text{ 匹配}\mid E,B\text{ guilty})\,P(B\text{ guilty}\mid E)\\
&=0.1\cdot\frac{10}{11}+1\cdot\frac{1}{11}
=\frac{1}{11}+\frac{1}{11}=\frac{2}{11}\approx0.1818.
\end{aligned}
$$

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
