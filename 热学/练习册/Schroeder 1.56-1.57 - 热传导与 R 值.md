---
tags: [物理, 热学, Schroeder, 习题解答]
科目: 热学
教材: Schroeder《An Introduction to Thermal Physics》
题号: [1.56, 1.57, 1.58, 1.59, 1.60]
类型: 习题解答
状态: 已完成
created: 2026-11-30
updated: 2026-11-30
关联: "[[Schroeder 练习追踪]] · [[热学/英文教材与练习册]]"
---

# Schroeder 1.56–1.60：热传导、$R$ 值与热损失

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
{(80)(180)}
=2.96\times10^2\ \mathrm{s}.
$$

所以

$$
\boxed{t\sim300\ \mathrm{s}\approx5\ \mathrm{min}}.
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
