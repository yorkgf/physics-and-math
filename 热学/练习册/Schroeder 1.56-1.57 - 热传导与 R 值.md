---
tags: [物理, 热学, Schroeder, 习题解答, 输运过程]
科目: 热学
教材: Schroeder《An Introduction to Thermal Physics》
题号: [1.56, 1.57, 1.58, 1.59, 1.60, 1.61, 1.62, 1.66]
类型: 习题解答
状态: 已完成
created: 2026-11-30
updated: 2026-12-01
关联: "[[Schroeder 练习追踪]] · [[热学/英文教材与练习册]]"
---
# Schroeder §1.7：输运过程全节（热传导 · 黏度 · 扩散）

## 使用数据

稳态一维热传导公式为

$$
H=\frac{dQ}{dt}=k_t A\frac{\Delta T}{\Delta x},
$$

其中 $H$ 是热流率，$k_t$ 是导热系数。材料取值：

- 空气：$k_t=0.026\ \mathrm{W\,m^{-1}\,K^{-1}}$
- 平板玻璃：$k_t=0.8\ \mathrm{W\,m^{-1}\,K^{-1}}$

---

## Problem 1.56

已知：

$$
\Delta x=1\ \mathrm{mm}=1.0\times10^{-3}\ \mathrm{m},\qquad
A=1.0\ \mathrm{m^2},\qquad
\Delta T=20\ \mathrm{K}.
$$

代入热传导公式：

$$
H=(0.026)(1.0)\frac{20}{1.0\times10^{-3}}
  =5.2\times10^2\ \mathrm{W}.
$$

因此，热流率为

$$
\boxed{H\approx520\ \mathrm{W}=0.52\ \mathrm{kW}}.
$$

热量由高温侧流向低温侧。

---

## Problem 1.57

定义

$$
R\equiv\frac{\Delta x}{k_t}.
$$

### (a) SI 单位下的 $R$ 值

平板玻璃的厚度为

$$
\Delta x_g=3.2\ \mathrm{mm}=3.2\times10^{-3}\ \mathrm{m}.
$$

所以

$$
R_g=\frac{3.2\times10^{-3}}{0.8}
   =4.0\times10^{-3}\ \mathrm{m^2\,K\,W^{-1}}.
$$

对于 $1\ \mathrm{mm}$ 厚的静止空气层，

$$
R_a=\frac{1.0\times10^{-3}}{0.026}
   =3.85\times10^{-2}\ \mathrm{m^2\,K\,W^{-1}}.
$$

答案为

$$
\boxed{R_g\approx4.0\times10^{-3}\ \mathrm{m^2\,K\,W^{-1}}},
\qquad
\boxed{R_a\approx3.85\times10^{-2}\ \mathrm{m^2\,K\,W^{-1}}}.
$$

### (b) SI 与英制单位的换算

英制 $R$ 值单位为

$$
\mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}.
$$

先换算热流密度：

$$
1\ \mathrm{W\,m^{-2}}
=\frac{3.41214\ \mathrm{Btu\,h^{-1}}}{10.7639\ \mathrm{ft^2}}
=0.316998\ \mathrm{Btu\,h^{-1}\,ft^{-2}}.
$$

又因为 $1\ \mathrm{K}=1.8\ ^\circ\mathrm{F}$，所以

$$
1\ \mathrm{m^2\,K\,W^{-1}}
=\frac{1.8}{0.316998}
=5.678\ \mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}.
$$

因此

$$
\boxed{1\ \mathrm{m^2\,K\,W^{-1}}
=5.678\ \mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}}.
$$

反过来，

$$
\boxed{1\ \mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}
=0.1761\ \mathrm{m^2\,K\,W^{-1}}}.
$$

将 (a) 的结果换算为英制单位：

| 材料 | SI：$\mathrm{m^2\,K\,W^{-1}}$ | 英制：$\mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}$ |
| --- | ---: | ---: |
| $3.2\ \mathrm{mm}$ 平板玻璃 | $0.00400$ | $0.0227$ |
| $1.0\ \mathrm{mm}$ 静止空气 | $0.0385$ | $0.218$ |

### (c) 复合层的 $R$ 值相加

设两层材料的 $R$ 值分别为

$$
R_1=\frac{\Delta x_1}{k_1},\qquad
R_2=\frac{\Delta x_2}{k_2}.
$$

稳态时，通过两层的热流率 $H$ 相同。由

$$
H=A\frac{\Delta T}{R}
$$

可得每层的温差：

$$
\Delta T_1=\frac{H}{A}R_1,\qquad
\Delta T_2=\frac{H}{A}R_2.
$$

总温差为

$$
\Delta T=\Delta T_1+\Delta T_2
=\frac{H}{A}(R_1+R_2).
$$

而复合层满足

$$
\Delta T=\frac{H}{A}R_{\mathrm{total}}.
$$

比较两式：

$$
\boxed{R_{\mathrm{total}}=R_1+R_2}.
$$

因此，串联复合层的总 $R$ 值等于各层 $R$ 值之和。

### (d) 双面空气层的窗户热损失

玻璃两侧各有一层 $1.0\ \mathrm{mm}$ 静止空气，因此

$$
R_{\mathrm{total}}
=R_g+2R_a
=0.00400+2(0.03846)
=0.0809\ \mathrm{m^2\,K\,W^{-1}}.
$$

英制单位下，

$$
R_{\mathrm{total}}
=0.0809\times5.678
=0.460\ \mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}.
$$

对于 $A=1.0\ \mathrm{m^2}$、$\Delta T=20\ \mathrm{K}$ 的窗户：

$$
H=A\frac{\Delta T}{R_{\mathrm{total}}}
=(1.0)\frac{20}{0.0809}
=2.47\times10^2\ \mathrm{W}.
$$

所以修订后的热损失估计为

$$
\boxed{H\approx247\ \mathrm{W}\approx0.25\ \mathrm{kW}}
$$

约等于

$$
\boxed{843\ \mathrm{Btu\,h^{-1}}}.
$$

与 Problem 1.56 中仅考虑 $1\ \mathrm{mm}$ 空气层的 $520\ \mathrm{W}$ 相比，加入玻璃及两侧空气层后，估算热损失约降低 $52\%$。其中两侧空气层贡献了约 $95\%$ 的总 $R$ 值；若风速增大，有效空气层变薄，实际热损失会更高。

---

## Problem 1.58

将 $3.5$ 英寸换算为 SI 单位：

$$
\Delta x=3.5\ \mathrm{in}
=3.5(0.0254\ \mathrm{m})
=0.0889\ \mathrm{m}.
$$

若空气完全静止，且只考虑空气的导热，则

$$
R_{\mathrm{still\ air}}
=\frac{\Delta x}{k_{\mathrm{air}}}
=\frac{0.0889}{0.026}
=3.42\ \mathrm{m^2\,K\,W^{-1}}.
$$

利用 Problem 1.57 的换算因子：

$$
R_{\mathrm{still\ air}}
=3.42(5.678)
=19.4\ \mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}.
$$

所以纯粹的静止空气导热给出

$$
\boxed{R_{\mathrm{still\ air}}\approx19.4\ \mathrm{ft^2\,^\circ F\,h\,Btu^{-1}}}.
$$

这比参考表中的垂直空气间层 $R=1.0$ 大约大 $19$ 倍。原因不是计算错误，而是实际空气间层中的空气会发生对流，并且两个表面之间还有辐射传热。把对流和辐射都折算进去后，参考空气层的等效导热系数为

$$
k_{\mathrm{eff}}
=\frac{0.0889}{1.0/5.678}
\approx0.50\ \mathrm{W\,m^{-1}\,K^{-1}},
$$

约为空气导热系数 $0.026\ \mathrm{W\,m^{-1}K^{-1}}$ 的 $19$ 倍。

因此两个参考值是合理的：

- 真正静止、只靠导热的空气层应当具有很高的 $R$ 值；
- 实际垂直空气间层因对流和辐射而只有 $R\approx1.0$；
- 玻璃纤维会把空气限制在细小孔隙中，抑制对流，并减弱辐射传热，所以 $R=10.9$ 远高于开放空气间层是合理的。

---

## Problem 1.59

### 估算模型

取一个约 $2000\ \mathrm{ft^2}$、层高 $8\ \mathrm{ft}$ 的单层住宅，室外 $-10^\circ\mathrm{C}$、室内 $20^\circ\mathrm{C}$，所以

$$
\Delta T=30\ \mathrm{K}=54\ ^\circ\mathrm{F}.
$$

设屋顶和地板各为 $2000\ \mathrm{ft^2}$，墙体总面积为 $1440\ \mathrm{ft^2}$，其中窗户占 $216\ \mathrm{ft^2}$，不透明墙体为 $1224\ \mathrm{ft^2}$。使用典型冷气候住宅的近似 $R$ 值：

| 部位 | 面积 $A$（$\mathrm{ft^2}$） | $R$（英制） | $A/R$（$\mathrm{Btu\,h^{-1}\,^\circ F^{-1}}$） |
| --- | ---: | ---: | ---: |
| 不透明墙体 | 1224 | 13 | 94.2 |
| 窗户 | 216 | 2 | 108 |
| 屋顶 | 2000 | 30 | 66.7 |
| 地板 | 2000 | 20 | 100 |

总传热系数面积乘积为

$$
\sum_i\frac{A_i}{R_i}
=368.8\ \mathrm{Btu\,h^{-1}\,^\circ F^{-1}}.
$$

因此传导热损失率约为

$$
H=\left(\sum_i\frac{A_i}{R_i}\right)\Delta T
=368.8(54)
=1.99\times10^4\ \mathrm{Btu\,h^{-1}}.
$$

换算为 SI：

$$
\boxed{H\approx5.8\ \mathrm{kW}}.
$$

一个月按 $30$ 天、即 $720$ 小时计算：

$$
E=Ht
\approx1.43\times10^7\ \mathrm{Btu}
=143\ \mathrm{therms}
=4.20\times10^3\ \mathrm{kWh}.
$$

按题目给出的费率，直接替换这些能量的成本约为

$$
\text{天然气：}\quad
143(0.50)=\$72,
$$

以及

$$
\text{电加热：}\quad
4.20\times10^3(0.07)=\$294.
$$

若考虑天然气炉约 $80\%$ 的效率，实际燃气费用约为 $72/0.8=\$90$。因此，在冷气候、面积和保温条件大致如上时，单纯通过窗户、墙体、屋顶和地板的传导损失对应约 $5.8\ \mathrm{kW}$、每月约 $143$ therms，燃气费用在约 $\$70$–$\$90$ 的量级；若用电阻加热，则约 $\$300$。实际住宅账单还会包括漏风、生活热水和电器，因此真实冬季燃气账单为 $\$100$–$\$200$ 与该估计处于同一数量级。

---

## Problem 1.60

设：

$$
L=0.20\ \mathrm{m},\qquad
\rho=7900\ \mathrm{kg\,m^{-3}},\qquad
c=450\ \mathrm{J\,kg^{-1}\,K^{-1}}.
$$

铁的导热系数约为

$$
k_{\mathrm{Fe}}\approx80\ \mathrm{W\,m^{-1}\,K^{-1}}.
$$

把手底部迅速达到 $200^\circ\mathrm{C}$，初始温度取室温 $20^\circ\mathrm{C}$。取裸手难以握住的温度约为 $50^\circ\mathrm{C}$。

用热容量和沿把手的热传导作数量级估计。加热把手所需的能量为

$$
E=\rho A Lc(50-20),
$$

而沿长度 $L$ 的热传导率约为

$$
H=\frac{k_{\mathrm{Fe}}A(200-50)}{L}.
$$

面积 $A$ 消去，因此

$$
t\sim\frac{E}{H}
=\frac{\rho cL^2(50-20)}
{k_{\mathrm{Fe}}(200-50)}.
$$

代入数值：

$$
t\sim
\frac{(7900)(450)(0.20)^2(30)}
{(80)(150)}
=3.56\times10^2\ \mathrm{s}.
$$

所以

$$
\boxed{t\sim356\ \mathrm{s}\approx5.9\ \mathrm{min}}.
$$

更严格地，铁的热扩散率为

$$
\alpha=\frac{k_{\mathrm{Fe}}}{\rho c}
\approx2.25\times10^{-5}\ \mathrm{m^2\,s^{-1}},
$$

对应长度尺度 $L$ 的扩散时间为

$$
\frac{L^2}{\alpha}\approx1.8\times10^3\ \mathrm{s}\approx30\ \mathrm{min}.
$$

因此把手末端在几分钟后开始明显升温，在约 $5$–$8$ 分钟内达到难以直接握住的温度范围；具体时间会随“太热”的温度阈值、把手截面形状以及表面对流和辐射散热而变化。若把手侧表面散热显著，实际时间还会比上面的无散热估计更长。

### 检验：上面的 $E/H$ 估计其实是集总（lumped）模型

上面的能量收支式

$$
E=\rho A L c(50-20),\qquad
H=\frac{k_{\mathrm{Fe}}A(200-50)}{L}
$$

隐含了一个很强的假设：**整根把手在同一时刻都处于同一温度**。$E$ 用 $(50-20)$ 乘以全部质量，等于说把手已经均匀升温到 $50^\circ\mathrm{C}$；这是集总热容（lumped capacitance）模型。可是 $H$ 又假设了一个 $(200-50)/L$ 的固定线性温度梯度——“处处同温”和“存在 $150\ \mathrm{K}$ 梯度”两者是互相矛盾的，所以这个式子只能算数量级猜测，不是自洽的推导。

判据是 Biot 数。集总模型要求 $\mathrm{Bi}=hL/k\ll1$（内部导热远快于边界换热）。这里锅底端被强行维持在 $200^\circ\mathrm{C}$，相当于 $h\to\infty$，$\mathrm{Bi}\to\infty$，集总模型形式上不成立：把手内部必然存在强烈的温度梯度。

数值求解一维热扩散方程（$x=0$ 端恒为 $200^\circ\mathrm{C}$，末端与侧面绝热）可见，当末端刚升到 $50^\circ\mathrm{C}$ 时（$t\approx3.0\times10^2\ \mathrm{s}$），沿把手的温度分布为

$$
\begin{array}{c|ccccc}
x\ (\mathrm{cm}) & 0 & 5 & 10 & 15 & 20\\\hline
T\ ({}^\circ\mathrm{C}) & 200 & 140 & 91 & 60 & 50
\end{array}
$$

平均温度约 $103^\circ\mathrm{C}$，**实际储存的热量是集总假设 $(50-20)$ 的约 $2.8$ 倍**。所以 $E$ 明显算少了。

正确的解法是把它当扩散问题。

**(1) 半无限大固体解。** 表面温度突升为 $T_s$ 时 $T(x,t)=T_i+(T_s-T_i)\operatorname{erfc}\!\big(x/2\sqrt{\alpha t}\big)$。令 $T(L)=50^\circ\mathrm{C}$，即 $\operatorname{erfc}\eta=(50-20)/(200-20)=1/6$，得 $\eta=0.978$，于是

$$
t=\frac{1}{(2\eta)^2}\frac{L^2}{\alpha}
=0.26\times1.8\times10^3\ \mathrm{s}
\approx4.7\times10^2\ \mathrm{s}\approx8\ \mathrm{min}.
$$

**(2) 有限长杆（末端绝热）**的级数解给出 $t\approx3.1\times10^2\ \mathrm{s}\approx5\ \mathrm{min}$，比半无限大解快，因为绝热末端把热量“顶”了回来；数值解同为 $\approx3.0\times10^2\ \mathrm{s}$。若再计入侧面对流（$h=10\ \mathrm{W\,m^{-2}K^{-1}}$，半径 $5$–$10\ \mathrm{mm}$），时间延长到 $\approx3.4\times10^2\ \mathrm{s}$。

**为什么集总估计的数量级还是对的？** 两个大误差相消了：

- 能量少算约 $2.8$ 倍（实际平均温度 $103^\circ\mathrm{C}$ 而非 $50^\circ\mathrm{C}$）；
- 热流也少算约同样倍数。早期热端附近梯度是 $\Delta T/\sqrt{\pi\alpha t}$ 量级（$t=1\ \mathrm{s}$ 时约 $2\times10^4\ \mathrm{K\,m^{-1}}$），远大于假设的 $750\ \mathrm{K\,m^{-1}}$；整个过程平均有效梯度约 $2.5\times10^3\ \mathrm{K\,m^{-1}}$，相当于 $\Delta T\approx500\ \mathrm{K}\gg150\ \mathrm{K}$。

更本质的写法是：这类估计只能是

$$
t\sim f\!\left(\frac{\Delta T_{\text{阈值}}}{\Delta T_{\text{驱动}}}\right)\frac{L^2}{\alpha},
$$

唯一可靠的时间尺度是 $L^2/\alpha\approx1.8\times10^3\ \mathrm{s}$。集总法给出无量纲因子 $30/150=0.2$，严格的 $\operatorname{erfc}$ 解给出 $1/(2\eta)^2=0.26$，两者相差 $30\%$，所以最终答案 $t\sim300\text{--}500\ \mathrm{s}$ 可以保留为数量级，但应表述为“约 $5$–$8$ 分钟量级”，且理由来自扩散而非集总热容。

> [!warning] 算术笔误
> 较早草稿在代入时误用了 $180$，得到 $296\ \mathrm{s}$；本节已改用 $200-50=150$，得到 $356\ \mathrm{s}$。这也说明集总式对分母取哪个 $\Delta T$ 很敏感，本身就不可靠。

---

## Problem 1.61

温度随深度的梯度为

$$
\left|\frac{dT}{dx}\right|
=\frac{20^\circ\mathrm{C}}{1\ \mathrm{km}}
=\frac{20}{1000}
=0.020\ \mathrm{K\,m^{-1}}.
$$

热流密度大小为

$$
q=k_t\left|\frac{dT}{dx}\right|
=(2.5)(0.020)
=5.0\times10^{-2}\ \mathrm{W\,m^{-2}}.
$$

因此每平方米的热流率为

$$
\boxed{q\approx0.050\ \mathrm{W\,m^{-2}}}.
$$

地球半径为 $R_E=6400\ \mathrm{km}=6.4\times10^6\ \mathrm{m}$，表面积为

$$
S=4\pi R_E^2
=4\pi(6.4\times10^6)^2
\approx5.15\times10^{14}\ \mathrm{m^2}.
$$

假设所有地点都有同样的热流密度，则地球通过传导损失热量的总功率为

$$
H=qS
=(5.0\times10^{-2})(5.15\times10^{14})
\approx2.6\times10^{13}\ \mathrm{W}.
$$

即

$$
\boxed{H\approx2.6\times10^{13}\ \mathrm{W}\approx26\ \mathrm{TW}}.
$$

这是数量级估计。实际地球热流会随地区、海洋地壳和地质构造而变化，全球总热流的常用估计值约为几十 TW，所以 $26\ \mathrm{TW}$ 与真实值同数量级。

---

## Problem 1.62

### 从微元能量守恒推导热方程

设杆的横截面积为 $\mathcal A$，密度为 $\rho$，比热为 $c$，导热系数为 $k_t$。热流密度为

$$
q_x=-k_t\frac{\partial T}{\partial x},
$$

所以通过截面的热流率为

$$
\dot Q(x,t)=\mathcal A q_x
=-k_t\mathcal A\frac{\partial T}{\partial x}.
$$

长度为 $\Delta x$ 的小段内能为

$$
U=\rho c(\mathcal A\Delta x)T.
$$

因此

$$
\frac{\partial U}{\partial t}
=\rho c\mathcal A\Delta x\frac{\partial T}{\partial t}.
$$

进入该小段的净热流率为

$$
\dot Q(x,t)-\dot Q(x+\Delta x,t)
=k_t\mathcal A
\left[
\frac{\partial T}{\partial x}(x+\Delta x,t)
-\frac{\partial T}{\partial x}(x,t)
\right].
$$

当 $\Delta x\to0$ 时，

$$
\dot Q(x,t)-\dot Q(x+\Delta x,t)
=k_t\mathcal A\Delta x
\frac{\partial^2T}{\partial x^2}.
$$

与内能变化率相等并约去 $\mathcal A\Delta x$：

$$
\rho c\frac{\partial T}{\partial t}
=k_t\frac{\partial^2T}{\partial x^2}.
$$

于是

$$
\boxed{
\frac{\partial T}{\partial t}
=K\frac{\partial^2T}{\partial x^2},
\qquad
K=\frac{k_t}{c\rho}
}.
$$

这里的 $K$ 是热扩散率，单位为 $\mathrm{m^2\,s^{-1}}$。

### 验证给定解

令

$$
u(x,t)=T(x,t)-T_0
=\frac{A}{\sqrt t}
\exp\left(-\frac{x^2}{4Kt}\right).
$$

对 $t$ 求导：

$$
\frac{\partial u}{\partial t}
=\frac{A}{t^{3/2}}
\exp\left(-\frac{x^2}{4Kt}\right)
\left(
\frac{x^2}{4Kt}-\frac12
\right).
$$

对 $x$ 求两次导数：

$$
\frac{\partial^2u}{\partial x^2}
=\frac{A}{t^{3/2}}
\exp\left(-\frac{x^2}{4Kt}\right)
\left(
\frac{x^2}{4K^2t}-\frac{1}{2K}
\right).
$$

因此

$$
K\frac{\partial^2u}{\partial x^2}
=\frac{\partial u}{\partial t}.
$$

又因为 $T_0$ 是常数，所以 $T=T_0+u$ 也满足热方程。

### 曲线与物理解释

下面取 $K=A=T_0=1$，画出 $t=0.25,\ 1,\ 4$ 时的曲线：

![[Schroeder 1.62 heat profiles.svg]]

解的形状是高斯型脉冲：

- 中心温度偏离背景为 $u(0,t)=A/\sqrt t$，随时间按 $t^{-1/2}$ 降低；
- 指数中的特征宽度为 $\sqrt{Kt}$，所以脉冲宽度按 $\sqrt{Kt}$ 增大；
- 正的 $A$ 表示初始热脉冲，负的 $A$ 表示初始冷脉冲；
- 热量向正、负 $x$ 两个方向对称扩散，局部峰被抹平，但总能量不变。

实际上，

$$
\int_{-\infty}^{\infty}(T-T_0)\,dx
=2A\sqrt{\pi K},
$$

与 $t$ 无关。乘上单位面积的热容 $\rho c$ 后，就得到守恒的多余能量。因此在 $t\to0$ 时，温度扰动集中在 $x=0$ 附近；随着时间增加，扰动展宽、峰值下降，任意固定位置最终都回到背景温度 $T_0$。

---

## Problem 1.66

> **题目**：仿照热导率的推导，给出理想气体黏度的近似公式，用密度、平均自由程与平均热速率表示；证明黏度与压强无关而正比于 $\sqrt T$；对室温空气做数值估计，并与正文给出的实验值（$19\ \mu\mathrm{Pa\,s}$）比较。

### 1. 模型：剪切流中的动量输运

两平行板间距 $\Delta z$，下板静止、上板以 $u_{x,\text{top}}$ 沿 $x$ 运动。气体作层流，宏观速度只随 $z$ 变化：$u_x=u_x(z)$。分子以热速率 $\bar v$ 在 $z$ 方向来回穿梭，每个分子把它**最后一次碰撞处**的宏观 $x$-动量 $m u_x$ 带到新位置——这就是动量的输运。温度正常时热速率为数百 m/s，远大于宏观流速，正是它把动量"抹"到相邻层。

### 2. 与热传导完全相同的两步估计

取 $z_0$ 平面两侧、厚各 $\ell$、面积各 $A$ 的两个盒子（与热传导补充节同一模型）。盒内各含质量 $\rho A\ell$，宏观 $x$-动量为

$$
P_1=\rho A\ell\, u_x\!\left(z_0-\frac{\ell}{2}\right),\qquad
P_2=\rho A\ell\, u_x\!\left(z_0+\frac{\ell}{2}\right).
$$

一个碰撞时间 $\Delta t\approx\ell/\bar v$ 内，穿过平面的净 $x$-动量约为（与热流推导同口径：只记账盒内朝对面运动的那一半分子——这是两盒记账法的人为约定，**不是**真实的单向通量比例；真实气体穿过任一平面的单向通量是 $\tfrac14 n\bar v$，六方向模型里则是 $1/6$）

$$
M_{\rm net}
\approx\frac12(P_1-P_2)
=\frac12\rho A\ell\left[u_x\!\left(z_0-\frac{\ell}{2}\right)-u_x\!\left(z_0+\frac{\ell}{2}\right)\right]
\approx-\frac12\rho A\ell^2\frac{du_x}{dz}.
$$

动量流的传输率就是作用在流体层上的力 $F_x=M_{\rm net}/\Delta t$，所以剪切应力为

$$
\frac{|F_x|}{A}
=\frac{|M_{\rm net}|}{A\,\Delta t}
\approx\frac12\rho\frac{\ell^{2}}{\Delta t}\left|\frac{du_x}{dz}\right|
=\frac12\rho\,\ell\left(\frac{\ell}{\Delta t}\right)\left|\frac{du_x}{dz}\right|
\approx\frac12\rho\,\bar v\,\ell\left|\frac{du_x}{dz}\right|
$$

> [!warning] 注意别把 $\ell^2$ 丢成 $\ell$
> 由 $M_{\rm net}\propto\rho A\ell^2\,|du_x/dz|$ 除以 $A\Delta t$ 时，中间式的 $\ell^2/\Delta t$ 才能靠 $\Delta t\approx\ell/\bar v$ 换成 $\ell\bar v$（$\ell^2/\ell=\ell$）。若中间式写成 $\ell/\Delta t$，整个式子的量纲就成了 $\mathrm{kg\,m^{-2}\,s^{-2}}$（Pa/m，压强梯度）而不是 Pa，等号链断裂。

与 (1.69) $\;|F_x|/A=\eta\,|du_x/dz|$ 对照：

$$
\boxed{\eta\approx\frac12\,\rho\,\bar v\,\ell}
$$

> [!note] 与标准动理论的因子差异
> 标准推导 $\eta\approx\frac13\rho\bar v\ell$ 与本笔记的 $\frac12$ 口径差 $3/2$ 倍，但**不是**只把"一半分子"换成"1/6 的分子"得来的：若只换通量分数、仍用两侧中心相距 $\ell$ 的盒，会得到 $\frac16\rho\bar v\ell$，比 $\frac13$ 还小 2 倍。标准做法同时把两侧的取样距离取到 $\pm\ell$（总间隔 $2\ell$）：$(1/6)\times(2\ell)=\ell/3$，于是 $\eta=\tfrac13\rho\bar v\ell$。同属数量级估计；**本笔记采用与热导率补充节一致的"半穿越"口径（系数 $1/2$）**，因此 $k_t$、$\eta$、$D$ 三个系数用同一因子，横向比较时口径一致。

### 3. 与压强无关、正比于 $\sqrt T$

用硬球自由程

$$
\ell\approx\frac{1}{\sqrt2\,\pi d^2}\frac{kT}{P}
=\frac{1}{\sqrt2\,\pi d^2\,n},
$$

其中 $d$ 为分子直径。则

$$
\rho\,\ell
=\frac{Pm}{kT}\cdot\frac{kT}{\sqrt2\,\pi d^2 P}
=\frac{m}{\sqrt2\,\pi d^2},
$$

**密度与压强的依赖完全相消**——只剩分子质量与碰撞截面。因此同温下

$$
\boxed{\eta\ \text{与压强无关}}.
$$

而平均热速率

$$
\bar v=\sqrt{\frac{8kT}{\pi m}}\ \propto\ \sqrt T,
$$

所以

$$
\boxed{\eta\propto\sqrt T}.
$$

物理读法（正文原意）：密度大时单位体积携带的动量多，但每飞一次只能走更短的距离；两个效应恰好抵消，只剩"飞得多快"的温度因子。

### 4. 室温空气的数值检验

| 量 | 取值（293 K，1 atm） |
| --- | --- |
| $\bar v=\sqrt{8kT/\pi m}$（空气平均分子量 ≈ 29 u） | ≈ 463 m/s |
| 分子有效直径 $d$（空气分子的动力学直径，硬球近似） | ≈ 3.7 Å |
| $\ell=1/(\sqrt2\pi d^2)\cdot kT/P$（含 $\sqrt2$ 修正） | ≈ 66 nm |
| $\rho=Pm/kT$ | ≈ 1.2 kg/m³ |

> [!warning] 两处 $\ell$ 口径不同，不可互换
> 热导率补充节的 $\ell\approx150\ \mathrm{nm}$ 是**数量级粗估**：取 $r=1.5$ Å、无 $\sqrt2$ 修正（$\ell\approx V/(4\pi r^2N)$）。本节是**较精的硬球值**：$d\approx3.7$ Å、含 $\sqrt2$（$1/(\sqrt2\pi d^2n)$），两者差约 2.3 倍。各节数值检验按各自的 $\ell$ 进行：若把 66 nm 代回热导率检验，$k_t\approx0.013\ \mathrm{W\,m^{-1}K^{-1}}$，只有实测 0.026 的一半；反之把 150 nm 代入黏度，$\eta\approx4.2\times10^{-5}$，比实验值偏大约 2.2 倍。粗估对上实验一半靠运气（$d$ 与因子 $1/2$ 的选择都在"凑"），别把两节的"与实验吻合"当成同一件事。

$$
\eta\approx\frac12(1.2)(463)(6.6\times10^{-8})
\approx1.8\times10^{-5}\ \mathrm{Pa\,s}
=\boxed{18\ \mu\mathrm{Pa\,s}}.
$$

实验值 $19\ \mu\mathrm{Pa\,s}$——偏差约 $4\%$（精确算 $18.3$ vs $19$，为 $3.6\%$）。对这种粗糙模型而言近乎"巧合级"的好结果——它与 $d=3.7$ Å 和 $1/2$ 因子的选择强相关（见上方警告框），别把 4% 当成模型精度的证明（$1/3$ 口径给 $1.2\times10^{-5}$，偏约 $36\%$；两者都在一个数量级内）。

### 5. 为什么液体黏度随温度升高而下降

正文数据：

| 流体 | $\eta$（$\mathrm{Pa\,s}$） | 备注 |
| --- | ---: | --- |
| 空气（室温） | $1.9\times10^{-5}$ | 气体，随 $T$ 升而升 |
| 水（0 °C） | $1.8\times10^{-3}$ | |
| 水（100 °C） | $2.8\times10^{-4}$ | 升温降约 6.4 倍 |
| SAE 10 机油（室温） | $0.25$ | |

- **气体**：动量靠分子自由飞行搬运，$\eta\propto\bar v\propto\sqrt T$——温度越高动量传得越快，黏度**上升**。
- **液体**：分子间强相互作用（吸引势 + 氢键网络）把近邻"扣"在一起，流动需要分子越过势垒与近邻重排，而不是自由飞行；升温提供更多可越过势垒的热能（自由体积也随之增大），重排更容易，所以黏度**下降**。
- **固体**：理想化说法是"黏度趋近无穷大"（短时标下近邻永久键合）；实际上固体存在蠕变，在地质时间尺度上能流动（地幔对流即一例）。

单位：$\mathrm{Pa\,s}$ 是 SI 单位；cgs 的 poise（$\mathrm{dyn\,s\,cm^{-2}}$）$=0.1\ \mathrm{Pa\,s}$，即 $1\ \mathrm{Pa\,s}=10$ poise——同一黏度用 poise 计的数值是用 Pa·s 计的 **10 倍**。

---

## 教材补充：理想气体的热导率（式 1.62–1.67）

### 1. 平均自由程

把所有其他分子暂时看成固定点，只让一个分子运动。若分子半径为 $r$，两分子中心相距 $2r$ 时发生碰撞。等效地，可把运动分子放大成半径 $2r$ 的球，把其他分子看成点。

运动分子走过长度 $\ell$ 时扫出圆柱体积

$$
V_{\mathrm{cylinder}}=\pi(2r)^2\ell=4\pi r^2\ell.
$$

当这个体积与每个分子平均占据的体积 $V/N$ 相当时，大概率发生一次碰撞。因此

$$
\boxed{
\ell\approx\frac{1}{4\pi r^2}\frac{V}{N}
}.
$$

这是数量级估计：它忽略了其他分子的运动以及碰撞路程的统计分布，而且分子并没有明确、坚硬的边界，所以精确结果只会相差一个接近 $1$ 的数值因子。

对室温、常压空气，取

$$
r=1.5\ \text{Å}=1.5\times10^{-10}\ \mathrm{m},
\qquad
\frac VN=\frac{kT}{P}\approx4\times10^{-26}\ \mathrm{m^3},
$$

则

$$
\ell
\approx
\frac{4\times10^{-26}}
{4\pi(1.5\times10^{-10})^2}
\approx1.4\times10^{-7}\ \mathrm{m}
\approx150\ \mathrm{nm}.
$$

分子的平均间距约为

$$
d\sim\left(\frac VN\right)^{1/3}
\approx3.4\ \mathrm{nm},
$$

所以 $\ell/d\approx40$：稀薄气体中，分子在碰撞前确实可以越过许多近邻。

若分子平均速率为 $\bar v\approx v_{\mathrm{rms}}\approx500\ \mathrm{m/s}$，则平均碰撞时间约为

$$
\Delta t\approx\frac{\ell}{\bar v}
\approx\frac{1.5\times10^{-7}}{500}
\approx3\times10^{-10}\ \mathrm{s}.
$$

### 2. 用自由程估计热流

在温度沿 $x$ 方向变化的气体中，考虑一个垂直于 $x$ 轴的平面。两侧各取厚度约为 $\ell$、横截面积为 $A$ 的气体盒。

经过时间 $\Delta t$，从左侧跨过平面的分子大约来自左边的盒；从右侧跨过平面的分子来自右边的盒。记账时只算盒内朝对面运动的那一半分子（两盒记账法的约定，见黏度节的说明），因此净能量流约为

$$
Q_{\mathrm{net}}
=\frac12(U_1-U_2).
$$

若两个盒子的热容均为 $C_V$，且两盒中心相距 $\ell$，则

$$
U_1-U_2
=-C_V(T_2-T_1)
\approx-C_V\ell\frac{dT}{dx}.
$$

所以一个碰撞时间内的净能量流为

$$
Q_{\mathrm{net}}
\approx
-\frac12C_V\ell\frac{dT}{dx}.
$$

热流率是 $Q_{\mathrm{net}}/\Delta t$。与 Fourier 定律

$$
H=-k_tA\frac{dT}{dx}
$$
g l m
比较，得到

$$
k_t
\approx
\frac12\frac{C_V\ell}{A\Delta t}.
$$

利用 $A\ell=V$ 和 $\Delta t\approx\ell/\bar v$：

$$
\boxed{
k_t
\approx
\frac12\frac{C_V}{V}\ell\bar v
}.
$$

### 3. 温度与压强依赖关系

理想气体的定容热容为

$$
C_V=\frac f2Nk,
$$

所以单位体积热容为

$$
\frac{C_V}{V}
=\frac{f}{2}\frac{Nk}{V}
=\frac{f}{2}\frac PT.
$$

代入热导率公式：

$$
k_t
\approx
\frac12
\left(\frac f2\frac PT\right)
\ell\bar v.
$$

平均自由程满足 $\ell\propto V/N$。在理想气体中，改变压强时，$V/N$ 与 $P$ 成反比，而 $C_V/V$ 与 $P$ 成正比，两者相消。因此理想气体的热导率近似与压强无关。

在压强固定、温度变化不太大且 $f$ 基本不变时，$\ell$ 的压强因子被消去，只剩平均分子速率

$$
\bar v\propto\sqrt T.
$$

因此

$$
\boxed{k_t\propto\sqrt T}.
$$

多种气体的实验数据在 $k_t$ 对 $\sqrt T$ 的图上近似为直线，支持这一动理论结论。

### 4. 空气的数值检验

室温、常压空气取 $f=5$、$P\approx10^5\ \mathrm{N/m^2}$、$T\approx300\ \mathrm K$：

$$
\frac{C_V}{V}
=\frac52\frac PT
\approx800\ \mathrm{J\,m^{-3}\,K^{-1}}.
$$

于是

$$
k_t
\approx
\frac12
(800)
(1.5\times10^{-7})
(500)
\approx0.030\ \mathrm{W\,m^{-1}\,K^{-1}}.
$$

这与教材按未完全四舍五入的数据得到的 $0.031\ \mathrm{W\,m^{-1}\,K^{-1}}$ 一致，也与空气热导率的测量值 $0.026\ \mathrm{W\,m^{-1}\,K^{-1}}$ 只差约 $15\%$–$20\%$。对如此粗糙的球形分子、固定其他分子和平均自由程模型来说，这是很好的结果。

> [!note] 动理论的适用范围
> 平衡态的宏观性质通常不必追踪每个分子的运动；但只要问题涉及输运速率，例如热导、黏滞和扩散，就必须估计分子携带能量、动量或质量穿越某个平面的速率，这正是动理论不可替代的地方。

---

## 教材补充：扩散（Fick 定律、扩散系数与扩散方程）

热传导搬运**能量**、黏度搬运**动量**、扩散搬运**粒子数**——三者是同一副动理论骨架，只是"被搬运的量"不同。

### 1. Fick 定律（式 1.70）

一维情况下，粒子数通量（单位面积单位时间的净粒子流）与数密度梯度成正比：

$$
J_x=-D\frac{dn}{dx},
$$

其中 $D$ 为扩散系数（$\mathrm{m^2\,s^{-1}}$）。负号表示粒子从高密度流向低密度。它与 Fourier 定律 $q=-k_t\,dT/dx$、Newton 黏性定律 $F_x/A=-\eta\,du_x/dz$ 一一对应（本笔记其余部分沿用 $z$ 记号，与前两过程一致）。

与 $k_t$、$\eta$ 不同，$D$ **同时取决于扩散的分子与所处的介质**——同一分子在气体、液体里可差三四个数量级（教材数值，室温附近）：

| 体系 | $D$（$\mathrm{m^2\,s^{-1}}$） |
| --- | ---: |
| 水中的 $\mathrm{H^+}$ | $9\times10^{-9}$ |
| 水中的蔗糖 | $5\times10^{-10}$ |
| 水中的蛋白质 | 几个 $\times10^{-11}$ |
| 空气中的 CO（室温常压） | $2\times10^{-5}$ |

分子越小、介质越"稀"（气相平均自由程长），$D$ 越大。

### 2. 教材算例：食用色素多久"爬"满一杯水（式 1.71）

要把 $N$ 个色素分子从杯底送到液面（距离 $\Delta x\approx0.1\ \mathrm m$），由 Fick 定律估算通量（教材式 1.71）：

$$
\frac{N}{A\,\Delta t}=D\,\frac{N/V}{\Delta x}.
$$

设杯中液体体积就是 $V=A\,\Delta x$，两侧 $N$ 相消，得一个**极简判据**：

$$
\boxed{\Delta t\approx\frac{\Delta x^2}{D}}
$$

取 $D\sim10^{-9}\ \mathrm{m^2\,s^{-1}}$（水中中等分子的量级）：

$$
\Delta t\approx\frac{(0.1)^2}{10^{-9}}=10^7\ \mathrm s\approx\textbf{四个月}.
$$

而实际倒一滴色素，几分钟就均匀了——主导机制是**对流**（倒色素时的扰动、温差引起的微流），扩散只负责微观尺度的最后混合。这与 Problem 1.58 的教训同构：静止空气是隔热好手，但真实空气间层被对流击穿；**"梯度驱动的输运"在液体和气体里常常被流动完全淹没**。

### 3. 用自由程估计 $D$（即 Problem 1.70 的推导）

同一"两盒 + 半穿越"模型：两侧盒各含 $nA\ell$ 个分子，一个碰撞时间 $\Delta t\approx\ell/\bar v$ 内净穿过平面的粒子数

$$
N_{\rm net}\approx\frac12\left(n_1-n_2\right)A\ell
\approx-\frac12A\ell^2\frac{dn}{dz}.
$$

除以 $A\Delta t$ 得通量，与 Fick 定律对照：

$$
\boxed{D\approx\frac12\,\bar v\,\ell}.
$$

（教材 Problem 1.70 要求对理想气体导出 $D\sim\bar v\ell$、对空气算出数值并与 $2\times10^{-5}$ 比较、再讨论固定 $P$ 下的 $T$ 依赖——上面三步正是该题的完整解。）

### 4. 扩散方程（即 Problem 1.69 的推导）

粒子数守恒（连续性方程）

$$
\frac{\partial n}{\partial t}+\frac{\partial J_z}{\partial z}=0,
$$

代入 Fick 定律得

$$
\boxed{\frac{\partial n}{\partial t}=D\frac{\partial^2 n}{\partial z^2}}.
$$

它与热方程 $\partial_tT=K\partial_x^2T$ 完全同构：热扩散率 $K=k_t/(\rho c)$ 换成扩散系数 $D$，温度 $T$ 换成数密度 $n$。Problem 1.69 要求从流入 $\Delta x$ 薄层的净通量出发推出此式并指出与 Problem 1.62 热方程的相似性——**同一数学，换个被输运的量**。

### 5. 温度与压强依赖（与另两个系数不同！）

$$
D\approx\frac12\bar v\ell
\ \propto\ \sqrt T\cdot\frac{T}{P}
\quad\Rightarrow\quad
\boxed{D\propto\frac{T^{3/2}}{P}}.
$$

- 固定 $T$：$D\propto1/P$——**压强越低扩散越快**（自由程变长）。
- 固定 $P$：$D\propto T^{3/2}$（Problem 1.70 最后一问）。

这是输运"三兄弟"里唯一**明显依赖压强**的一个：热导率与黏度靠"密度 × 自由程"的相消而独立于 $P$；扩散没有密度因子可消，自由程的 $1/P$ 直接留在外面。

### 6. 数值与例子

$$
D_{\rm air}\approx\frac12(463)(6.6\times10^{-8})
\approx1.5\times10^{-5}\ \mathrm{m^2\,s^{-1}},
$$

与教材引用的实验值（室温常压、气体中 $D\sim2\times10^{-5}$，如 CO–空气）同量级（$1/3$ 口径给 $1\times10^{-5}$，同样量级）。

- **香水过房间（Problem 1.68 预演）**：只靠扩散穿过 $3\ \mathrm m$ 需要 $t\sim\Delta x^2/D\approx9/(1.5\times10^{-5})\approx6\times10^{5}\ \mathrm s$，约**一周**。实际闻到香味远快于此——又是**对流**（气流、体温引起的流动）在干活，扩散只负责最后几厘米。1.68 的问题意识正是"扩散是不是房间里传香的主导机制？"——答案是否。
- **1 分钟扩散多远（Problem 1.67 预演）**：由 $\Delta t=\Delta x^2/D$ 反解，$\Delta x\sim\sqrt{D\,\Delta t}$——水中 $D\sim10^{-9}$ 时 1 分钟只走 $\sqrt{10^{-9}\times60}\approx0.25\ \mathrm{mm}$；空气中 $D\sim2\times10^{-5}$ 时走 $\sqrt{2\times10^{-5}\times60}\approx3.5\ \mathrm{cm}$（空气一例是笔记延伸，1.67 本身只问水中）。**扩散距离按 $\sqrt t$ 增长**，是它"慢"的根源：要走 10 倍远，得等 100 倍久。
- **氦气球（笔记联想）**：氦原子比空气分子小且轻，穿过橡皮壁的扩散通量远大于空气向内的通量，气球在一两天内瘪掉。
- **同位素分离（笔记联想，接 Problem 1.20）**：$^{235}\mathrm{UF_6}$ 与 $^{238}\mathrm{UF_6}$ 的平均速率相差约 $0.43\%$，多级气体扩散可逐级富集 $^{235}\mathrm U$——曼哈顿计划的气体扩散厂（K-25）正是这一原理。

### 7. 习题指引（1.67–1.70，可选跟进）

| 题号 | 内容 | 所需工具（本笔记均已备齐） |
| --- | --- | --- |
| 1.67 | 食用色素/糖在水中 1 分钟扩散多远 | $\Delta x\sim\sqrt{D\Delta t}$（§6） |
| 1.68 | 香水只靠扩散过房间要多久？扩散是否主导？ | $\Delta t\sim\Delta x^2/D$ + 对流判断（§2、§6） |
| 1.69 | 由流入 $\Delta x$ 薄层的净通量导出 Fick 第二定律，并与 1.62 的热方程比较 | §4 推导 |
| 1.70 | 对理想气体导出 $D$、算空气数值、比实验值、讨论 $T$ 依赖 | §3、§5 |

---

## §1.7 小结：三种输运过程

| 过程 | 被搬运的量 | 唯象定律 | 动理论系数 | 温度依赖 | 压强依赖 |
| --- | --- | --- | --- | --- | --- |
| 热传导 | 能量 | $q=-k_t\,dT/dz$ | $k_t\approx\frac12\frac{C_V}{V}\bar v\ell$ | $\propto\sqrt T$ | 无关 |
| 黏度 | 动量 | $F_x/A=-\eta\,du_x/dz$ | $\eta\approx\frac12\rho\bar v\ell$ | $\propto\sqrt T$ | 无关 |
| 扩散 | 粒子数 | $J_z=-D\,dn/dz$ | $D\approx\frac12\bar v\ell$ | $\propto T^{3/2}$（固定 $P$） | $\propto1/P$（固定 $T$） |

三条定律同构：**通量 = −（输运系数）×（被搬运量的梯度）**。三个系数同源：

$$
\text{输运系数}\ \sim\ \bar v\,\ell\ \times\ \text{（该量的体积密度）},
$$

而"密度依赖"的命运决定压强依赖：$k_t$ 与 $\eta$ 的"密度 × 自由程"相消于 $P$，$D$ 没有密度可消，于是 $D\propto1/P$。

**§1.7 到此收口**：热传导（能量）→ 黏度（动量）→ 扩散（粒子数），三种过程一套骨架。下一站 Ch2 §2.1 两态顺磁体——多重度与熵。
