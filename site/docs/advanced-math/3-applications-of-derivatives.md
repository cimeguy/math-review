---
title: 导数应用
---

# 导数应用

## 函数中值定理

都假定$f(x)$在$[a,b]$上连续。

### 有界与最值定理

<strong>定理：</strong>$m\leqslant f(x)\leqslant M$，其中$m$，$M$分别为$f(x)$在$[a,b]$上的最大值和最小值。

### 介值定理

<strong>定理：</strong>当$m\leqslant\mu\leqslant M$，存在$\xi\in[a,b]$，使得$f(\xi)=\mu$。

### 平均值定理

<strong>定理：</strong>当$a<x_1<x_2<\cdots<x_n<b$时，在$[x_1,x_n]$内至少存在一点$\xi$，使得$f(\xi)=\dfrac{f(x_1)+f(x_2)+\cdots+f(x_n)}{n}$。

证明：已知$f(x)$在$[x_1,x_n]$上连续，根据有界与最值定理，$m\leqslant f(x)\leqslant M$。

即$m\leqslant f(x_1)\leqslant M$、$m\leqslant f(x_2)\leqslant M$……$m\leqslant f(x_n)\leqslant M$。

将这些式子全部相加，得到$nm\leqslant f(x_1)+f(x_2)+\cdots+f(x_n)\leqslant nM$。

所以$m\leqslant\dfrac{f(x_1)+f(x_2)+\cdots+f(x_n)}{n}\leqslant m$。

由介值定理，可知存在$\xi\in[a,b]$使得$f(\xi)=\dfrac{f(x_1)+f(x_2)+\cdots+f(x_n)}{n}$。

### 零点定理

<strong>定理：</strong>当$f(a)\cdot f(b)<0$时，存在$\xi\in(a,b)$，使得$f(\xi)=0$。

::: cs
**零点定理 / 介值定理 = 二分法求根（bisection）的理论基础。** 零点定理说「$f(a)f(b)<0$ ⇒ 区间内必有根」，于是可以不断对半切、缩小区间逼近根——这正是数值库 root-finding 最稳的兜底算法：它只要求函数连续、端点异号，不需要导数，鲁棒但线性收敛（每轮精度翻一位二进制）。介值定理保证「连续函数能取到两端之间的任意高度」，也是「在单调数组上二分查找某个目标值一定能定位」这件事的连续版直觉。注意这些都是**存在性**定理，只回答「有没有」，不告诉你「在哪、有几个」。
:::

::: freshman
**闭区间连续函数四个定理的直觉：** 有界与最值（图像不会窜到无穷，必有最高点和最低点）、介值（一笔画过去，中间每个高度都经过）、零点（一端在 $x$ 轴上方、一端在下方，中间必穿过轴）。零点定理是证明「方程有解」最常用的工具：把方程整理成 $f(x)=0$，再找到两个**异号**的函数值 $f(a)$、$f(b)$ 即可断定 $(a,b)$ 内有根。记住结论只保证「存在」，不给位置也不给个数。
:::

## 微分中值定理

四个定理都是建立局部与整体的关系，利用导数控制函数，反之不能使用函数控制导数。

$\text{罗尔定理}\xrightleftharpoons[\text{特例：}f(a)=f(b)]{\text{泛化：任意端点值}}\text{拉格朗日中值定理}\xrightleftharpoons[\text{特例：}F(x)=x]{\text{泛化：参数方程}}\text{柯西中值定理}$

### 罗尔定理

#### 定义

极值<strong>定义：</strong>若$\exists\delta>0$，使$\forall x\in U(x_0,\delta)$恒有$f(x)\geqslant f(x_0)$，则$f(x)$在$x_0$处取极小值，恒有$f(x)\leqslant f(x_0)$，则$f(x)$在$x_0$处取极大值。

费马引理<strong>定义：</strong>若$f(x)$在$x_0$处取得极值，且$f(x)$在$x_0$处可导，则$f'(x_0)=0$。

罗尔定理<strong>定义：</strong>

1. $f(x)$在$[a,b]$上连续。
2. $f(x)$在$(a,b)$内可导。
3. $f(a)=f(b)$。

则$\exists\,\xi\in(a,b)$，使得$f'(\xi)=0$。

<!-- 此处原文为 TikZ 图示，网站暂略 -->

#### 推广

- 设$f(x)$在$(a,b)$内可导，$\lim\limits_{x\to a^+}f(x)=\lim\limits_{x\to b^-}f(x)=A$，则在$(a,b)$内至少存在一点$\xi$，使得$f'(\xi)=0$。
- 设$f(x)$在$(a,b)$内可导，$\lim\limits_{x\to a^+}f(x)=\lim\limits_{x\to b^-}f(x)=\pm\infty$，则在$(a,b)$内至少存在一点$\xi$，使得$f'(\xi)=0$。
- 设$f(x)$在$(a,+\infty)$内可导，$\lim\limits_{x\to a^+}f(x)=\lim\limits_{x\to+\infty}f(x)=A$，则在$(a,+\infty)$内至少存在一点$\xi$，使得$f'(\xi)=0$。
- 设$f(x)$在$(\infty,+\infty)$内可导，$\lim\limits_{x\to-\infty}f(x)=\lim\limits_{x\to+\infty}f(x)=A$，则在$(-\infty,+\infty)$内至少存在一点$\xi$，使得$f'(\xi)=0$。

### 拉格朗日中值定理

1. $f(x)$在$[a,b]$上连续。
2. $f(x)$在$(a,b)$内可导。

则$\exists\,\xi\in(a,b)$，使得$f(b)-f(a)=f'(\xi)(b-a)$。

拉格朗日中值定理的几何意义：若连续曲线$y=f(x)$的弧$\overgroup{AB}$上除端点外处处具有不垂直于$x$轴的切线，则这弧上至少有一点$C$使曲线在该点处的切线平行于弦$AB$。

其中$f(b)-f(a)=f'[a+\theta(b-a)](b-a)(0<\theta<1)$，$\because f'(\xi)=f'[a+(\xi-a)]=f'[a+\dfrac{\xi-a}{b-a}(b-a)]$。

有限增量公式<strong>定义：</strong>$\Delta y=f(x_0+\Delta x)-f(x_0)=f'[x_0+\theta\Delta x]\Delta x(0<\theta<1)$。

有限增量公式中的$\Delta x$不一定很小，这个是一个增量的准确公式。即将增量$\Delta y$用$\Delta x$和该线段上某点的导数来表示，与微分值不同的是这个是个准确值而不是近似值，但是不好用，因为$\theta$未知。

推论：$f(x)$在$I$上连续且可导，则$I$上$f(x)=C\Leftrightarrow f'(x)\equiv 0$。

<strong>例题：</strong>证明$x>0$时，$\dfrac{x}{1+x}<\ln(1+x)<x$。

证明：令$f(x)=\ln x$，又$\ln 1=0$，$\therefore\ln(1+x)=\ln(1+x)-\ln 1$。

根据拉格朗日中值定理$\ln(1+x)-\ln 1=f'(\xi)x=\dfrac{x}{\xi}(1<\xi<1+x)$。

又$\dfrac{x}{1+x}<\dfrac{x}{\xi}<x$，$\therefore$得证。

::: cs
**拉格朗日中值定理 $f(b)-f(a)=f'(\xi)(b-a)$ 是「用导数控制函数增量」的利器，在算法分析里无处不在。** 若 $|f'(x)|\leqslant L$（导数有界，即 **Lipschitz 连续**），立刻得到 $|f(b)-f(a)|\leqslant L|b-a|$——这条 Lipschitz 界是梯度下降收敛性证明、神经网络对输入扰动的稳定性（对抗鲁棒性）、以及数值误差传播分析的共同支点。优化里推导「梯度下降每一步目标函数下降多少」，本质就是对损失函数用中值定理 / 泰勒展开，把 $f$ 的变化量 bound 在梯度和步长上。
:::

::: freshman
**三大中值定理记一条主线：** 罗尔（两端等高 $\Rightarrow$ 中间必有水平切线 $f'(\xi)=0$）$\to$ 拉格朗日（去掉「两端等高」，结论变成「切线平行于割线」）$\to$ 柯西（再推广到参数方程、两个函数之比）。用法套路固定：要证含 $f(b)-f(a)$ 或某点导数的等式/不等式，先**构造辅助函数** $F(x)$，验证它连续、可导，再套定理。本节例题证 $\dfrac{x}{1+x}<\ln(1+x)<x$ 就是令 $f(x)=\ln x$ 套拉格朗日的范例。
:::

### 柯西中值定理

1. $f(x)$与$F(x)$在$[a,b]$上连续。
2. $f(x)$与$F(x)$在$(a,b)$内可导，且$\forall x\in(a,b)$，$F'(x)\neq 0$。

则$\exists\,\xi\in(a,b)$，使得$\dfrac{f(b)-f(a)}{F(b)-F(a)}=\dfrac{f'(\xi)}{F'(\xi)}$。

### 泰勒中值定理

即携带拉格朗日余项的泰勒公式。

设$f(x)$在区间$I$上$(n+1)$阶可导，$x_0\in I$，那么对$\forall x\in I$，$\exists\xi$使得$f(x)=f(x_0)+f'(x_0)(x-x_0)+\cdots+\dfrac{f^{(n)}(x_0)}{n!}(x-x_0)^n+R_n(x)$。

拉格朗日型余项：$R_n(x)=\dfrac{f^{(n+1)(\xi)}}{(n+1)!}(x-x_0)^{n+1}$，$\xi\in I$。用于证明。

陪亚诺型余项：$R_n(x)=o((x-x_0)^n)$。用于求极限，因为余项太粗糙。

## 洛必达法则

### 定理

若当$x\to a$或$x\to\infty$时两个函数$f(x)F(x)$都趋向0或无穷大，那么极限$\lim\limits_{x\to \frac{a}{\infty}}\dfrac{f(x)}{F(x)}$可能存在，也可能不存在，这种极限就是不定式。

<strong>定理：</strong>

1. 当$x\to a\text{或}\infty$时，函数$f(x)$，$g(x)$都趋向0或无穷大。
2. $f'(x)$和$F'(x)$在点$a$的某去心邻域内，或$\vert x\vert$大于充分大的正数时，存在，且$g'(x)\neq 0$。
3. $\lim\limits_{x\to a}\dfrac{f'(x)}{g'(x)}$或$\lim\limits_{x\to\infty}\dfrac{f'(x)}{g'(x)}$存在或无穷大。
4. $\lim\limits_{x\to a}\dfrac{f(x)}{g(x)}=\lim\limits_{x\to a}\dfrac{f'(x)}{g'(x)}$或$\lim\limits_{x\to\infty}\dfrac{f(x)}{g(x)}=\lim\limits_{x\to\infty}\dfrac{f'(x)}{g'(x)}$。

### 注意事项

1. 如果函数比值不为$\dfrac{0}{0}$或$\dfrac{\infty}{\infty}$型，则不能使用洛必达法则。
2. 若求导后极限仍为$\dfrac{0}{0}$或$\dfrac{\infty}{\infty}$型，则可以继续使用洛必达法则。
3. 若$\lim\limits_{x\to a}\dfrac{f'(x)}{g'(x)}$不存在且不为$\infty$，不能反推$\lim\limits_{x\to a}\dfrac{f(x)}{g(x)}$不存在也不为$\infty$，这时候洛必达法则是失效的。
4. 洛必达法则除了可以解决$\dfrac{0}{0}$型、$\dfrac{\infty}{\infty}$型，还可以将$0\cdot\infty$、$\infty-\infty$、$1^\infty$、$\infty^0$、$0^0$类型进行变型来使用洛必达。

对于第三个注意点：$\lim\limits_{x\to 0}\dfrac{x^2\cdot\sin\dfrac{1}{x}}{x}=\lim\limits_{x\to 0}x\cdot\sin\dfrac{1}{x}=0$。

而使用洛必达法则：

$\lim\limits_{x\to 0}\dfrac{x^2\cdot\sin\dfrac{1}{x}}{x}=\lim\limits_{x\to 0}\left(2x\cdot\sin\dfrac{1}{x}-\cos\dfrac{1}{x}\right)=\lim\limits_{x\to 0}\left(-\cos\dfrac{1}{x}\right)=\text{不存在}$

::: cs
**洛必达把 $\dfrac{0}{0}$、$\dfrac{\infty}{\infty}$ 的极限换成导数之比，本质是「用局部线性化来估比值」。** 但工程上要小心两点：① 它是**解析/符号**工具，数值上直接算 $0/0$ 只会得到 `NaN`，真要数值逼近极限得靠泰勒展开或 Richardson 外推；② 注意点 3「导数比的极限不存在，不能反推原极限不存在」对应一个真实陷阱——含 $\sin\frac{1}{x}$ 这类振荡项时洛必达会失效，得回到夹逼或等价无穷小。分析算法增长量级时比较两个量的比值（如 $\dfrac{n}{\log n}$ 的趋势）也是同款 $\frac{\infty}{\infty}$ 思路。
:::

::: freshman
**洛必达不是万能钥匙，用之前先确认是不是 $\dfrac{0}{0}$ 或 $\dfrac{\infty}{\infty}$ 型**——不是这两型直接用就会算错。其他不定型（$0\cdot\infty$、$\infty-\infty$、$1^\infty$ 等）必须先通分或取对数，**变形**成这两型才能用。还有两点：洛必达「求不出来」不等于「极限不存在」（见上面 $\sin\frac{1}{x}$ 的例子）；能用等价无穷小 / 泰勒解决的，往往比反复求导更快、更不容易出错。
:::

## 泰勒公式

非常重要。过去的很多定义如等价无穷小都是基于泰勒公式。

### 定义

是一个用函数在某点的信息描述其附近取值的公式。如果函数满足一定的条件，泰勒公式可以用函数在某一点的各阶导数值做系数构建一个多项式来近似表达这个函数。即形式：$f(x)=\sum ax^n$。

简单来说，泰勒公式就是一个近似表达函数的公式。其增量趋向0。

对于泰勒公式以及之前的中值定理等相关延申见[知乎回答](https://www.zhihu.com/question/25627482)。

### 泰勒定理

拉格朗日定理是泰勒定理的特例。泰勒定理也称为泰勒中值定理，与之前的三大中值定理组成四大中值定理，前面的三大中值定理建立函数与一阶导数的关系，而泰勒定理建立函数与高阶导数之间的关系。

#### 皮亚诺余项

设$f(x)$在$x_0$处$n$阶可微，则$f(x)=\sum\limits_{k=0}^n\dfrac{f^{(k)}(x_0)}{k!}(x-x_0)^k+o((x-x_0)^n)$。这个就是带皮亚诺余项的泰勒公式。

$f(x)=\sum\limits_{k=0}^n\dfrac{f^{(k)}(x_0)}{k!}(x-x_0)^k$就是$f(x)$在$x_0$处的$n$次泰勒多项式，$o((x-x_0)^n)$就是函数的皮亚诺余项。

缺点：

1. 只给出余项的定性描述，不能进行定量分析。
2. 适用范围小。

#### 拉格朗日余项

设$f(x)$在$x_0$处$n+1$阶可微，$x_0\in I$则$\forall x\in I$，$\exists\,\xi\in I(\xi\in(x_0,x))$使得$f(x)=\sum\limits_{k=0}^n\dfrac{f^{(k)}(x_0)}{k!}(x-x_0)^k+\dfrac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}$。这个就是带拉格朗日余项的泰勒公式。

$R_n(x)=\dfrac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}$就是函数的拉格朗日余项。

根据拉格朗日中值定理推广的方式：$R_n(x)=\dfrac{f^{(n+1)}[x_0+\theta(x-x_0)]}{(n+1)!}(x-x_0)^{n+1}(\theta\in(0,1))$。

若$\vert f^{(n+1)}(x)\vert\leqslant M$，则$\vert R_n(x)\vert=\dfrac{\vert f^{(n+1)}(\xi)\vert}{(n+1)!}\vert x-x_0\vert^{n+1}\leqslant\dfrac{M}{(n+1)!}\vert x-x_0\vert^{n-1}$。

特点：

1. 进行定量研究。
2. 可以进行整体的研究。
3. 计算量较大。

::: cs
**拉格朗日余项给出了「截断到 $n$ 阶后误差有多大」的定量上界** $|R_n(x)|\leqslant\dfrac{M}{(n+1)!}|x-x_0|^{n+1}$，这是数值计算的命根子：数学库算 $\sin$、$e^x$ 时先估这个余项，才能决定取几项就够机器精度；浮点误差分析、数值积分（辛普森法的误差项含四阶导）、ODE 求解器的「阶数」都靠它。机器学习里把损失 $L(\theta)$ 在当前点做泰勒展开——只留一阶就是**梯度下降**，留到二阶（带 Hessian）就是**牛顿法**；余项的大小决定了二次近似是否可信、信赖域（trust region）该取多大。皮亚诺余项只说「比 $(x-x_0)^n$ 高阶」，是定性的、用于求极限；拉格朗日余项能定量、用于估界与证明——分工正如本节所写。
:::

::: freshman
**两种余项别记混：** 皮亚诺余项 $o((x-x_0)^n)$ 只告诉你「剩下的部分很小」，适合**求极限**（配麦克劳林公式用）；拉格朗日余项带一个 $\xi$，能算出误差到底多大，适合**证明和估值**。求高阶导数 $f^{(n)}(0)$ 的套路（如本节 $y=x^3\sin x$ 求 $y^{(6)}(0)$）是：把函数展成幂级数，再让 $x^n$ 项的系数等于 $\dfrac{f^{(n)}(0)}{n!}$，比硬求 6 次导省力得多。麦克劳林那 8 个展开式建议背熟——常用等价无穷小其实就是它们「只取第一项」。
:::

### 泰勒展开

#### 麦克劳林公式

当$x_0=0$时$f(x)=f(0)+f'(0)x+\dfrac{f''(0)}{2!}x^2+\cdots+\dfrac{f^{(n)(0)}}{n!}x^n+\text{余项}$为麦克劳林公式：

1. $\sin x=x-\dfrac{x^3}{3!}+o(x^3)=(-1)^{n-1}\dfrac{x^{2n-1}}{(2n-1)!}$。
2. $\cos x=1-\dfrac{x^2}{2!}+\dfrac{x^4}{4!}+o(x^4)=(-1)^n\dfrac{x^{2n}}{(2n)!}$。
3. $\arcsin x=x+\dfrac{x^3}{3!}+o(x^3)=\dfrac{x^{2n-1}}{(2n-1)!}$。
4. $\tan x=x+\dfrac{x^3}{3}+o(x^3)$。
5. $\arctan x=x-\dfrac{x^3}{3}+o(x^3)$。
6. $\ln(1+x)=x-\dfrac{x^2}{2}+\dfrac{x^3}{3}+o(x^3)=(-1)^n\dfrac{x^n}{n}$。
7. $e^x=1+x+\dfrac{x^2}{2!}+\dfrac{x^3}{3!}+o(x^3)=\dfrac{x^n}{n!}$。
8. $(1+x)^\alpha=1+\alpha\cdot x+\dfrac{\alpha\cdot(\alpha-1)}{2!}x^2+o(x^2)$。

其中$o(x^\alpha)$为佩亚诺余项，其非常小。

同样可以对泰勒展开式进行变形：$x-\sin x\sim\dfrac{x^3}{6}$，$x+\sin x\sim 2x$。

如：

$\lim\limits_{x\to 0}\dfrac{[\sin x-\sin(\sin x)]\sin x}{x^4}=\dfrac{\dfrac{1}{6}\sin^3x\cdot\sin x}{x^4}=\dfrac{\dfrac{1}{6}\sin^4x}{x^4}=\dfrac{1}{6}$

#### 泰勒公式计算

先写出$y=f(x)$的泰勒公式或麦克劳林公式，再通过比较系数来获得$f^{(n)}(x_0)$：

1. 任何一个无穷阶可导的函数（在收敛的情况下）都可以写为：
$y=f(x)=\sum_{n=0}^\infty\dfrac{f^{(n)}(x_0)}{n!}(x-x_0)^n$ 或 $y=f(x)=\sum_{n=0}^\infty\dfrac{f^{(n)}(0)}{n!}x^n$。
2. 给出的任意一个具体的无穷阶可导函数$y=f(x)$都可以通过已知的公式展开为幂级数。
3. 而函数的展开式具有唯一性，比较步骤一步骤二的公式的系数就可以获取倒$f^{(n)}(x_0)$或$f^{(n)}(0)$。

<strong>例题：</strong>设$y=x^3\sin x$，求$y^{(6)}(0)$。

解：①$y=\sum_{n=0}^\infty\dfrac{y^{(n)}(0)}{n!}x^n$。

$\because$需要结果的导数阶数为6，所以最后得到的次数为6就可以了。

②$\therefore y=x^3\left(x-\dfrac{1}{6}x^3+\cdots\right)=x^4-\dfrac{1}{6}x^6+\cdots$（不要写$o(x^n)$，因为这里$x$并不是趋向0的）。

③步骤一的抽象函数当$n=6$时为$\dfrac{y^{(6)}(0)}{6!}x^6$，它应该与步骤二得到的$x^4-\dfrac{1}{6}x^6+\cdots$的6阶项的系数相等。

$\therefore \dfrac{y^{(6)}(0)}{6!}=-\dfrac{1}{6}\Rightarrow y^{(6)}(0)=-5!=-120$。

### 展开幂的选择

泰勒公式展开时应该展开到多少次幂？

#### $\dfrac{A}{B}$ 型，上下同阶

当分母或分子式$x$的$k$次幂那么应该把分母或分子展开到对应的次数幂。

如$\lim\limits_{x\to 0}\dfrac{x-\sin x}{x^3}$展开为三次：

$\lim\limits_{x\to 0}\dfrac{x-\sin x}{x^3}=\lim\limits_{x\to 0}\dfrac{x-\left[x-\dfrac{1}{6}x^3+o(x^3)\right]}{x^3}=\lim\limits_{x\to 0}\dfrac{\dfrac{1}{6}x^3+o(x^3)}{x^3}=\dfrac{1}{6}$

#### $A-B$ 型，幂次最高

将$A$，$B$分别展到他们系数不相等的$x$的最高次幂为止。

如已知当$x\to 0$时，$\cos x-e^{-\frac{x^2}{2}}$与$ax^k$为等价无穷小，求$a$，$b$。

泰勒展开：

$\cos x-e^{-\frac{x^2}{2}}= 1-\dfrac{x^2}{2}+\dfrac{1}{24}x^4+o(x^4)-\left(1-\dfrac{x^2}{2}+\dfrac{1}{8}x^4+o(x^4)\right)$

$=-\dfrac{1}{12}x^4+o(x^4)\sim -\dfrac{1}{12}x^4$

$\therefore a=-\dfrac{1}{12},b=4$。

<strong>例题：</strong>求解$\lim\limits_{x\to 0}\dfrac{\sin^2x-x^2}{e^{x^4}-1}$。

解：首先由泰勒展开式$e^x=1+x+o(x)$，得到$e^x-1\sim x$。

$\therefore e^{x^4}-1\sim x^4$。

然后泰勒展开：

$x-\sin x=1\cdot x^1+0\cdot x^3 - (1\cdot x^1-\dfrac{1}{6}x^3+o(x^3))= \dfrac{1}{6}x^3+o(x^3)\sim\dfrac{1}{6}x^3$

$x+\sin x=x-(-\sin x)=1\cdot x^1-(-1\cdot x^1)+o(x)=2x+o(x)\sim 2x$

$\therefore\lim\limits_{x\to 0}\dfrac{\sin^2x-x^2}{e^{x^4}-1}=\lim\limits_{x\to 0}\dfrac{(\sin x+x)(\sin x-x)}{x^4}=\lim\limits_{x\to 0}\dfrac{2x\cdot\left(-\dfrac{1}{6}x^3\right)}{x^4}=-\dfrac{1}{3}$

## 函数单调性与曲线凹凸性

### 函数单调性

<strong>定理：</strong>

1. 函数$f(x)$在区间$[a,b]$上连续，在$(a,b)$内可导。
2. 若$(a,b)$内$f'(x)\geqslant 0$，且等号只有有限个点上成立，则$f(x)$在$[a,b]$上单调增加。
3. 若$(a,b)$内$f'(x)\leqslant 0$，且等号只有有限个点上成立，则$f(x)$在$[a,b]$上单调减少。

<strong>例题：</strong>证明$x>0$时，$x-\dfrac{x^3}{6}<\sin x<x$。

证明：首先令$f(x)=x-\sin x$，而$f(0)=0$。

$f'(x)=1-\cos x\geqslant 0$，则$f(x)$在$R$上递增。

$\therefore$在$(0,+\infty]$上$f(x)>f(0)=0$，即$x>\sin x$。

令$g(x)=\sin x-x-\dfrac{x^3}{6}$，而$g(0)=0$。

$g'(x)=\cos x-1+\dfrac{x^2}{2}\geqslant 0$，则$g(x)$在$R$上递增。

$\therefore$在$(0,+\infty]$上$g(x)>g(0)=0$，即$\sin x>x-\dfrac{x^3}{6}$。

得证。

### 曲线凹凸性与拐点

<strong>定义：</strong>若函数$f(x)$在区间$I$上连续，且对$I$上任意两点$x_1,x_2$恒有：

1. $f(\dfrac{x_1+x_2}{2})<\dfrac{f(x_1)+f(x_2)}{2}$，则$f(x)$在$I$上凹。
2. $f(\dfrac{x_1+x_2}{2})>\dfrac{f(x_1)+f(x_2)}{2}$，则$f(x)$在$I$上凸。

而当凹凸性发生改变的点就是拐点。

<strong>定理：</strong>

1. 函数$f(x)$在区间$[a,b]$上连续，在$(a,b)$内二阶可导。
2. 若$(a,b)$内$f''(x)>0$，则$f(x)$在$[a,b]$上凹。
3. 若$(a,b)$内$f'(x)<0$，则$f(x)$在$[a,b]$上凸。

拐点的二阶导数等于0，或拐点在二阶导数不存在的点。

<strong>例题：</strong>证明凹凸性与二阶导数的关系。

证明：不妨先证明凹函数与二阶导数的关系。已知$f''(x)>0$

不妨设$x_1<x_2$，且$\dfrac{x_1+x_2}{2}=x_0$。

$f(x_1)+f(x_2)-2(x_0)=[f(x_2)-f(x_0)]-[f(x_1)-f(x_0)]$

$\xRightarrow{\text{拉格朗日中值定理}}=f'(\xi_2)(x_2-x_0)-f'(\xi_1)(x_0-x_1)=\dfrac{x_2-x_1}{2}[f'(\xi_2)-f'(\xi_1)]>0$

$\therefore f''(x)>0\Rightarrow f(\dfrac{x_1+x_2}{2})<\dfrac{f(x_1)+f(x_2)}{2}$。

::: cs
**「一阶导判单调、二阶导判凹凸」是连续优化的地基。** $f'(x)$ 的符号 $\leftrightarrow$ 迭代是否在下降（梯度下降沿负梯度走，保证目标值单调减小）；$f''(x)$（多维里就是 **Hessian** 矩阵）刻画弯曲方向。注意一个术语错位：本书把 $f''>0$（开口向上）叫**凹**，而优化课里把它叫**凸函数（convex）**——指的是同一类函数。凸函数最大的好处是「局部最优即全局最优」，所以线性回归、逻辑回归、SVM、LASSO 这些凸优化问题能保证收敛到全局最优解；而一般神经网络是非凸的，只能找到局部极小。Hessian 的正定性与特征值还决定问题的**条件数**和收敛速度。拐点 $\leftrightarrow$ 凹凸切换、二阶信息变号的位置。
:::

::: freshman
**判性态的标准套路记牢：** 求 $f'$，$f'>0$ 单调增、$f'<0$ 单调减；求 $f''$，$f''>0$ 图像「开口向上」（本书叫**凹**）、$f''<0$「开口向下」（本书叫**凸**），$f''$ 变号的点就是**拐点**。要提醒一个最容易踩的坑：本书的「凹/凸」命名和很多教材、和优化课里的「convex 凸函数」**正好相反**——这里 $f''>0$ 反而叫「凹」。别去死记名字，认准「**二阶导为正 → 开口朝上**」就不会错。记忆法：凹像盆子能盛水（对应最小值），凸像山顶（对应最大值）。
:::

## 函数极值与最值

### 函数极值

极值<strong>定义：</strong>若$\exists\,\delta>0$，使

$\forall x\in U(x_0,\delta)$恒有$f(x)\geqslant f(x_0)$，则$f(x)$在$x_0$取极小值。

$\forall x\in U(x_0,\delta)$恒有$f(x)\leqslant f(x_0)$，则$f(x)$在$x_0$取极大值。

<strong>定理：</strong>（极值必要条件）

若$f(x)$在$x_0$处可导，且$x_0$处取得极值，则$f'(x_0)=0$。

<strong>定理：</strong>（极值第一充分条件）

若$f(x)$在$\mathring{U}(x_0,\delta)$内可导，且$f'(x_0)=0$或在$x_0$连续。

1. 若$x<x_0$时，$f'(x)\geqslant 0$，$x>x_0$时$f'(x)\leqslant 0$，则$x_0$取得极大值。
2. 若$x>x_0$时，$f'(x)\geqslant 0$，$x<x_0$时$f'(x)\leqslant 0$，则$x_0$取得极小值。
3. 若$f'(x)$在$x_0$处不变号，则无极值点。

<strong>定理：</strong>（极值第二充分条件）

若$f'(x_0)=0$而且$f''(x_0)\neq 0$：

1. 当$f''(x_0)<0$，则$f(x)$在$x_0$取极大值。
2. 当$f''(x_0)>0$，则$f(x)$在$x_0$取极小值。

<strong>定理：</strong>（极值第三充分条件）

若$f(x)$在$x_0$处$n(n\geqslant2)$阶可导，且$f'(x_0)=f''(x_0)=\cdots=f^{(n-1)}(x_0)=0$，$f^{(n)}(x_0)\neq0$，则：

1. 当$n$为偶数时$f(x)$在$x_0$取得极值。当$f^{(n)}(x_0)<0$，则$f(x)$在$x_0$取极大值，当$f^{(n)}(x_0)>0$，则$f(x)$在$x_0$取极小值。
2. 当$n$为奇数时$f(x)$在$x_0$处无极值。

### 函数最值

#### 连续函数闭区间最值

1. 求出$f(x)$在$(a,b)$内的驻点和不可导的点$x_1,x_2\cdots,x_n$。
2. 求出函数值$f(x_1),f(x_2)\cdots,f(x_n)$与端点值$f(a),f(b)$。
3. 比较求出最值。

#### 最值应用题

1. 建立目标函数并确定定义域。
2. 求出驻点并计算值。

::: cs
**求极值/最值 = 最优化问题，是机器学习训练的本体。** $f'(x)=0$ 的驻点 $\leftrightarrow$ 梯度为零的点（$\nabla f=0$），梯度下降就是不断朝 $-f'$ 方向挪、直到逼近驻点；极值第二充分条件用 $f''(x_0)$ 的正负判极大极小 $\leftrightarrow$ 多维里用 **Hessian** 正定（极小）/ 负定（极大）/ 不定（**鞍点 saddle point**）来判别。深度学习的高维损失面上鞍点远多于局部极小，是优化的主要障碍。务必记住「**驻点 $\neq$ 极值点**」（$f'=0$ 也可能是鞍点或拐点），对应代码里不能只凭梯度归零就认定收敛到了最优。闭区间最值要把驻点、不可导点、**端点**一起比，这正对应带约束优化里「最优解可能落在可行域边界」（KKT、边界解）。
:::

::: freshman
**先分清极值和最值：** 极值是**局部**概念（只跟附近邻域比，一个函数可以有好几个极大、极小值）；最值是**全局**概念（整个区间上最大/最小，各最多一个）。求极值流程：先求 $f'=0$ 的驻点和 $f'$ 不存在的点，再用第一充分条件（看 $f'$ 在该点**是否变号**）或第二充分条件（看 $f''$ 正负）判定。求闭区间最值更省事：把所有驻点、不可导点的函数值，连同两个端点值 $f(a)$、$f(b)$ 全算出来，最大的就是最大值、最小的就是最小值——**千万别漏端点**。易错点：$f'(x_0)=0$ 不一定是极值点（如 $y=x^3$ 在 $0$ 处）。
:::

## 函数图像绘制

### 基本步骤

1. 确定函数定义域，并考察其奇偶性与周期性。
2. 求出一阶导数与二阶导数，并计算导数为0与不存在的点。
3. 根据导数判断增减性与凹凸性，并求出极值与拐点。
4. 求出渐近线。
5. 确定另外的特殊点。

### 函数渐近线

- 若$\lim\limits_{x\to\infty}f(x)=A$，那么$y=A$就是水平渐近线。
- 若$\lim\limits_{x\to x_0}f(x)=\infty$，那么$x=x_0$就是垂直渐近线。
- 若$\lim\limits_{x\to\infty}\dfrac{f(x)}{x}=a,b=\lim\limits_{x\to\infty}(f(x)-ax)$，那么$y=ax+b$就是斜渐近线。

考的比较多的是斜渐进性，计算较复杂，如果能写成$y=f(x)=ax+b+o(x)$，$o(x)$为$x\to\infty$的高阶无穷小，则能快速得到斜渐进线。

::: cs
**渐近线描述「函数走向无穷时贴着哪条直线」，和算法的渐近复杂度是同一种思维。** 大 $O$ 记号 $O(g(n))$ 关心的正是 $n\to\infty$ 时运行时间「贴着哪条曲线增长」，常数和低阶项都丢掉——这恰好对应斜渐近线公式里 $o(x)$ 高阶无穷小被忽略。水平渐近线 $\leftrightarrow$ 耗时收敛到一个常数上界；求斜渐近线 $y=ax+b$ 时先取斜率 $a=\lim\frac{f(x)}{x}$、再取截距 $b$，和复杂度分析「先定主项量级、再看系数」的步骤如出一辙。
:::

::: freshman
**渐近线就是图像「越来越靠近、（一般）不相交」的那条直线，三类找全即可：** 水平（$x\to\infty$ 时 $f\to A$，得 $y=A$）、垂直（$x\to x_0$ 时 $f\to\infty$，得 $x=x_0$，常在分母为 0 处）、斜（先 $a=\lim\frac{f(x)}{x}$，再 $b=\lim(f(x)-ax)$，得 $y=ax+b$；$a$ 存在且有限才有斜渐近线）。画函数图像的整套流程（定义域 → 奇偶周期 → 升降凹凸 → 渐近线 → 特殊点）就是把本章所有工具串起来的一次综合演练。
:::

## 弧微分与曲率

### 弧微分

<!-- 此处原文为 TikZ 图示，网站暂略 -->

$\vert\overgroup{yy_0}\vert=S(x)$

$\Delta y=f(x+\Delta x)-f(x)$

$(\Delta s)^2\approx(\Delta x)^2+(\Delta y)^2$

当偏移量无穷小时，$y=f(x)$所构成的线段就是一条直线，所以：

<!-- 此处原文为 TikZ 图示，网站暂略 -->

$\textrm{d}y=f\,(x+\textrm{d}x)-f\,(x)$

$(\textrm{d}s)^2=(\textrm{d}x)^2+(\textrm{d}y)^2$

$\textrm{d}s=\sqrt{(\textrm{d}x)^2+(\textrm{d}y)^2}$（弧微分）

对于弧微分：

- 若直角坐标系下$y=f(x)$，$\textrm{d}s=\sqrt{1+\left(\dfrac{\textrm{d}y}{\textrm{d}x}\right)^2}\textrm{d}x=\sqrt{1+f'^2(x)}\textrm{d}x$，即$\textrm{d}s=\sqrt{1+f'^2(x)}\textrm{d}x$。
- 若参数方程下：$x=\phi(t),y=\psi(t)$，$\textrm{d}s=\sqrt{\left(\dfrac{\textrm{d}x}{\textrm{d}t}\right)^2+\left(\dfrac{\textrm{d}y}{\textrm{d}t}\right)^2}\textrm{d}t=\sqrt{\psi'^2(t)+\phi'^2(t)}\textrm{d}t$，即$\textrm{d}s=\sqrt{\psi'^2(t)+\phi'^2(t)}\textrm{d}t$。

### 曲率

曲率<strong>定义：</strong>表明曲线在某一点的弯曲程度的数值，针对曲线上某个点的切线方向角对弧长的转动率，通过微分来定义，表明曲线偏离直线的程度。曲率越大，表示曲线的弯曲程度越大。

曲率的倒数就是<strong>曲率半径</strong>。

两点切线改变角相同时，弯曲程度与两点之间的弧长度成反比。

两点之间的弧长度相同时，弯曲程度与两点切线改变角成正比。

<!-- 此处原文为 TikZ 图示，网站暂略 -->

<!-- 此处原文为 TikZ 图示，网站暂略 -->

<!-- 此处原文为 TikZ 图示，网站暂略 -->

$y-y_0$平均曲率：$\hat{k}=\dfrac{\vert\Delta\alpha\vert}{\vert\Delta s\vert}$。

$y$曲率：$k=\lim\limits_{\Delta x\to 0}\left\lvert\dfrac{\Delta\alpha}{\Delta s}\right\rvert=\left\lvert\dfrac{\textrm{d}\alpha}{\textrm{d}s}\right\rvert$（$\alpha$为$y$处切线与$x$轴所成角）。

需要对曲率公式进行化简，得到$s$与$\alpha$关于$x$的表示。根据弧微分的定义：$\textrm{d}s=\sqrt{1+f'^2(x)}\textrm{d}x$。

而对于$\alpha$：$\tan\alpha=y'=f'(x)$。

两边对$x$求导：$\sec^2\alpha\cdot\dfrac{\textrm{d}\alpha}{\textrm{d}x}=y''=f''(x)$。

又$\because\sec^2\alpha=1+\tan^2\alpha=1+y'^2$。

$\therefore\dfrac{\textrm{d}\alpha}{\textrm{d}x}=\dfrac{y''}{1+y'^2}\Rightarrow\textrm{d}\alpha=\dfrac{y''}{1+y\,'^2}\textrm{d}x$。

$\therefore$ <strong>定理：</strong>$k=\left\lvert\dfrac{\textrm{d}\alpha}{\textrm{d}s}\right\rvert=\dfrac{\vert y''\vert}{(1+y'^2)^{\frac{3}{2}}}$。

对于参数方程，$k=\dfrac{\vert y''x'-y'x''\vert}{\left(x'^2+y'^2\right)^{\frac{3}{2}}}$。

### 曲率半径

$\odot\,O$为函数$L$在点$X$处的曲率圆，该圆与$L$在$X$处相切，切线为$T$。

该点的曲率半径为$R$，其中$R=\dfrac{1}{K}$。

<!-- 此处原文为 TikZ 图示，网站暂略 -->

::: cs
**曲率 $k=\dfrac{|y''|}{(1+y'^2)^{3/2}}$ 量化「曲线弯得多急」，曲率半径 $R=\dfrac{1}{k}$ 是最贴合该点的圆的半径——这两者是计算机图形学和机器人学的日常工具。** CAD、字体、动画里的样条曲线常要求**曲率连续（$G^2$ 连续）**拼接才显得光滑不突兀；自动驾驶与机器人路径规划要限制路径曲率（车有最小转弯半径），并按曲率给速度上限。弧微分 $\textrm{d}s=\sqrt{1+f'^2}\,\textrm{d}x$ 则是数值计算弧长、渲染中累计路径长度的离散化基础。再往深看，「二阶导主导曲率」和优化里「Hessian 决定损失面的弯曲程度 / 条件数」是同一种二阶几何直觉。
:::

::: freshman
**这一节把「曲线弯曲程度」量化了。** 弧微分 $\textrm{d}s$ 是曲线上一小段的真实长度，就是勾股定理 $\textrm{d}s^2=\textrm{d}x^2+\textrm{d}y^2$ 的极限版；曲率 $k$ 越大越弯，$k=0$ 就是直线；曲率半径 $R=\dfrac{1}{k}$ 是在该点「最贴合」的那个圆的半径——弯得越急、圆越小、$R$ 越小。公式里分子是 $|y''|$（二阶导管弯曲），分母 $(1+y'^2)^{3/2}$ 做修正。记一个验算口诀：直线 $y''=0\Rightarrow$ 曲率为 $0$，要是你的公式算直线不为 0 就一定记错了。
:::
