---
title: 二次型
---

# 二次型

## 二次型

### 定义

$n$元变量$x_1,x_2,\cdots,x_n$的二次齐次多项式：

$
\begin{array}{cr}
    f(x_1,x_2,\cdots,x_n)= & a_{11}x_1^2+2a_{12}x_1x_2+\cdots+2a_{1n}x_1x_n \\
    & +a_{22}x_2^2+\cdots+2a_{2n}x_2x_n \\
    & \cdots \\
    & +a_{nn}x_n^2
\end{array}
$

这就是<strong>$n$元二次型</strong>，简称<strong>二次型</strong>。

$\because x_ix_j=x_jx_i$，令$a_{ij}=a_{ji}$（$i,j=1,2,\cdots,n$），则$2a_{ij}x_ix_j=a_{ij}x_ix_j+a_{ji}x_jx_i$：

$f(x_1,x_2,\cdots,x_n)=a_{11}x_1^2+a_{12}x_1x_2+\cdots+a_{1n}x_1x_n+a_{21}x_2x_1+a_{22}x_2^2+a_{2n}x_2x_n+\cdots+a_{n1}x_nx_1+a_{n2}x_nx_2+\cdots+a_{nn}x_n^2$，这个式子就是完全展开式。

$f(x_1,x_2,\cdots,x_n)=\sum\limits_{i=1}^n\sum\limits_{j=1}^na_{ij}x_ix_j$，这个就是和式。

::: cs
<strong>二次型 $x^TAx$ 是优化、统计、几何里无处不在的「二次能量」。</strong>机器学习的 L2 正则项 $\Vert w\Vert^2$、最小二乘的残差平方和、高斯分布指数上的 $(x-\mu)^T\Sigma^{-1}(x-\mu)$、物理里的动能/势能，本质都是二次型。优化中目标函数在极小点附近用二阶泰勒展开，二次项就是 Hessian 矩阵决定的二次型，它的正定性决定了是不是局部极小、牛顿法是否收敛。
:::

::: freshman
<strong>二次型就是「每一项都是二次」的多项式（如 $x_1^2$、$x_1x_2$）。</strong>没有一次项、没有常数项，全是 2 次。它和一元二次函数 $ax^2$ 是同一思想的多变量版本。注意求和式 $\sum\sum a_{ij}x_ix_j$ 里，交叉项 $x_ix_j$ 出现两次（$a_{ij}$ 和 $a_{ji}$），所以写矩阵时混合项系数要「对半分」给对称的两个位置。
:::

### 矩阵表示

二次型可以用矩阵来表示，即$f(x)=x^TAx$。其中$x$是列向量。

矩阵表示的重点就是找到中间的$A$，$A$是$f$的二次型矩阵。

方法是：$A$的主对角线元素$a_{ii}$是$x_i^2$的对应系数，$a_{ij}$与$a_{ji}$是混合项$x_ix_j$的系数的一半。

如一个二次型$f(x_1,x_2,x_3)=2x_1^2+5x_2^2+5x_3^2+4x_1x_2-4x_1x_3-8x_2x_3$

$=(x_1,x_2,x_3)\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)(x_1,x_2,x_3)^T$。

所以可以发现二次型矩阵就是一个对称矩阵，$A^T=A$，所以只要能写出二次型的就一定存在一个对称矩阵，就一定可以相似对角化。

::: cs
<strong>「二次型 ↔ 对称矩阵」的一一对应是写代码时的标准约定。</strong>同一个二次型可以用很多非对称矩阵表示，但我们永远取对称的那个（$a_{ij}=a_{ji}=$ 混合项系数的一半），这样才能保证特征值实、可正交对角化，数值库（如协方差矩阵、Hessian）也都按对称矩阵存储和分解。混合项系数「除以 2 再分到两边」是手算构造 $A$ 时最容易错的一步。
:::

::: freshman
<strong>从二次型写矩阵 $A$ 的口诀：平方项系数放对角，混合项系数除以二放两边。</strong>$x_i^2$ 的系数直接写到 $a_{ii}$；$x_ix_j$ 的系数取一半，同时填到 $a_{ij}$ 和 $a_{ji}$ 两个对称位置。这样得到的 $A$ 一定对称（$A^T=A$）。反过来给定对称 $A$ 也能还原二次型，二者可以自由互换。
:::

## 标准形与规范形

<strong>定义：</strong>若二次型中只含有平方项，没有混合项（交叉项，即所有交叉项的系数全部为0），形如$d_1x_1^2+d_2x_2^2+\cdots+d_nx_n^2$的二次型就是<strong>标准形</strong>。

<strong>定义：</strong>若标准形中系数$d_i$仅为1，0，-1，即形如$x_1^2+\cdots+x_p^2-x_{p+1}^2-\cdots-x_{p+q}^2$的二次型称为<strong>规范形</strong>。

其实二次型的标准形与规范形就是相似理论中的可逆矩阵相似对角化与实对称矩阵相似对角化的方法。

::: cs
<strong>化标准形 = 通过换坐标「消掉交叉项」，让二次型解耦。</strong>有了交叉项 $x_ix_j$，各变量纠缠在一起难以分析；标准形只剩平方项，等价于把椭球的轴转正、变量互相独立。统计里对协方差矩阵做这一步就是「白化/去相关」（PCA 后各主成分不相关）；优化里则是把一般二次型旋转成各轴独立的抛物面，便于逐维处理。合同变换 $B=C^TAC$ 正是这个换坐标的代数表达。
:::

::: freshman
<strong>标准形「只有平方项」，规范形更进一步「系数只剩 $+1/0/-1$」。</strong>区别在于规范形把每个平方项的系数也归一化了。它们都通过一次「换元」（线性变换 $x=Cy$）从原二次型得到。要把它和相似对角化区分开：这里关心的是 $C^TAC$（合同），不要求 $C$ 是正交阵，所以平方项前的系数不一定是特征值。
:::

### 合同变换

#### 线性变换

对于$n$元二次型$f(x_1,x_2,\cdots,x_n)$，若令$\left\{\begin{array}{l}
    x_1=c_{11}y_1+c_{12}y_2+\cdots+c_{1n}y_n \\
    x_2=c_{21}y_1+c_{22}y_2+\cdots+c_{2n}y_n \\
    \cdots \\
    x_n=c_{n1}y_1+c_{n2}y_2+\cdots+c_{nn}y_n
\end{array}\right.$

记$x=(x_1,x_2,\cdots,x_n)$，$C=\left(\begin{array}{cccc}
    c_{11} & c_{12} & \cdots & c_{1n} \\
    c_{21} & c_{22} & \cdots & c_{2n} \\
    \vdots & \vdots & \ddots & \vdots \\
    c_{n1} & c_{n2} & \cdots & c_{nn}
\end{array}\right)$，$y=(y_1,y_2,\cdots,y_n)$，则上式写为$x=Cy$称为$y_1,y_2,\cdots,y_n$到$x_1,x_2,\cdots,x_n$的<strong>线性变换</strong>。

若线性变换的系数矩阵$C$可逆，即$\vert C\vert\neq0$，则称为<strong>可逆线性变换</strong>。

若$f(x)=x^TAx$，令$x=Cy$，则$f(x)=(Cy)^TA(Cy)=y^T(C^TAC)y$，记$B=C^TAC$，则$f(x)=y^TBy=g(y)$，此时二次型$f(x)=x^TAx$通过线性变换$x=Cy$得到一个新二次型$g(y)=y^TBy$。即将二次型用$x$表示换成用$y$表示。

$x^TAx=y^TBy$这种改变表示方法的变换就是合同变换。

#### 定义

<strong>定义：</strong>二次型$f(x)$与$g(y)$的系数矩阵$A$与$B$满足$B=C^TAC$，这种关系就是<strong>合同变换</strong>。

设$AB$为$n$阶实对称矩阵，若存在可逆矩阵$C$，使得$C^TAC=B$，则称$AB$<strong>合同</strong>，记为$A\simeq B$，此时$f(x)$与$g(x)$为<strong>合同二次型</strong>。

若二次型$f(x)=x^TAx$合同于标准形$d_1x_1^2+d_2x_2^2+\cdots+d_nx_n^2$或合同于规范形$x_1^2+\cdots+x_p^2-x_{p+1}^2-\cdots-x_{p+q}^2$，则称$d_1x_1^2+d_2x_2^2+\cdots+d_nx_n^2$为$f(x)$的<strong>合同标准形</strong>或<strong>合同规范形</strong>。

#### 性质

1. 反身性：$A\simeq A$。取$C=E$。
2. 对称性：$A\simeq B$，$B\simeq A$。$A\simeq B$则$C^TAC=B$，$(C^T)^{-1}C^TACC^{-1}=(C^T)^{-1}BC^{-1}$，$A=(C^{-1})^TAB^{-1}$。
3. 传递性：$A\simeq B$，$B\simeq C$，$A\simeq C$。
4. $A\simeq B$，$r(A)=r(B)$。$C^TAC=B$，矩阵左右乘一个可逆矩阵，秩不变。
5. $A\simeq B$，$A^T=A\Leftrightarrow B^T=B$。$B^T=B$，即$(C^TAC)^T=C^TAC$，$C^TA^TC=C^TAC$，$(C^T)^{-1}C^TA^TCC^{-1}=(C^T)^{-1}C^TACC^{-1}$，$A^T=A$。
6. $A\simeq B$，$AB$可逆，则$A^{-1}\simeq B^{-1}$。
7. $A\simeq B$，$A^T\simeq B^T$。

### 配方法

也称为拉格朗日配方法。配方法与前面的特征值、相似、正交理论无关，是通过配方找到一个可逆的合同矩阵。

任何二次型均可通过配方法（做可逆线性变换）化为标准形与规范形，即对于任何实对称矩阵$A$，必存在可逆矩阵$C$，使得$C^TAC=\Lambda$，其中：

$\Lambda=\left(\begin{array}{cccc}
    d_1 \\
     & d_2 \\
     & & \ddots \\
     & & & d_n
\end{array}\right)$或$\Lambda=\left(\begin{array}{ccccccccc}
    A \\
     & B \\
     & & C \\
\end{array}\right)$，$A=\left(\begin{array}{ccc}
    1 \\
     & \ddots \\
     & & 1 \\
\end{array}\right)$，$B=\left(\begin{array}{ccc}
    -1 \\
     & \ddots \\
     & & -1 \\
\end{array}\right)$，$C=\left(\begin{array}{ccc}
    0 \\
     & \ddots \\
     & & 0 \\
\end{array}\right)$。

一个二次型可以通过相似对角化来求矩阵$\lambda$和$\xi$来化成标准形或规范形，而也可以通过配方法来更简单得到。

配方法的核心：将某个变量的平方项与其混合项一次性配成一个完全平方。

### 正交变换法

是对实对称矩阵相似对角化的正交变换的延伸。

::: cs
<strong>正交变换法 = 用「转坐标系」而非「拉伸坐标系」来化简，几何不失真。</strong>因为 $Q$ 是正交矩阵（$Q^{-1}=Q^T$），它只旋转/反射、不改变长度和夹角，所以化出的平方项系数恰好是特征值——这与配方法（系数任意）不同。它本质就是实对称矩阵的谱分解，也是 PCA 找主轴、把椭球转到与坐标轴对齐的标准操作。代价是要先求特征值与正交化的特征向量，比配方法算量大，但保留了几何意义。
:::

::: freshman
<strong>正交变换法与配方法都能化标准形，但「系数含义」不同。</strong>正交变换法用正交矩阵 $Q$，化出的平方项系数一定是特征值 $\lambda_i$；配方法用一般可逆矩阵，系数不一定是特征值（但正负号个数一致）。流程套实对称矩阵对角化那一套：求特征值 → 求特征向量 → 正交化单位化拼成 $Q$ → 令 $x=Qy$ 即得 $\sum\lambda_iy_i^2$。规范形不一定能直接用它得到。
:::

任何二次型均可通过正交变换法化为标准形（规范形不一定能表示出），即对于任何实对称矩阵$A$，必存在正交矩阵$Q$，使得$Q^TAQ=Q^{-1}AQ=\Lambda$，其中$\Lambda=\left(\begin{array}{cccc}
    \lambda_1 \\
     & \lambda_2 \\
     & & \ddots \\
     & & & \lambda_n
\end{array}\right)$。

二次型正交变换法基于实对称矩阵相似对角化：

1. 求出$A$的所有特征值$\lambda$。
2. 求出$A$的所有$\lambda$的特征向量$\xi$。
3. 将$(\xi_1,\xi_2,\cdots,\xi_n)$正交化、单位化为$(\eta_1,\eta_2,\cdots,\eta_n)$。
4. 令$Q=(\eta_1,\eta_2,\cdots,\eta_n)$，则$Q^{-1}AQ=Q^TAQ=\Lambda$。
5. 因为$f(x)=x^TAx$，代入$x=Qy$，$(Qy)^TA(Qy)=y^TQ^TAQy=y^T\Lambda y$。

### 惯性定理

<strong>定义：</strong>无论选取什么样的可逆线性变换，将二次型化为标准形或规范形，其正项个数$p$，负项个数$q$都是不变的，$p$称为<strong>正惯性指数</strong>，$q$称为<strong>负惯性指数</strong>。

::: cs
<strong>惯性定理（Sylvester 惯性律）说：正负平方项的个数是二次型的「指纹」，与化简路径无关。</strong>不管你用配方法还是正交变换、不管换了什么基，$(p,q)$ 始终不变。这给了我们一个判断两个对称矩阵是否合同的硬指标——同秩且同正负惯性指数即合同。在优化里，Hessian 的惯性指数（正/负/零特征值个数）直接告诉你一个临界点是极小、极大还是鞍点，数值上常用 LDL 分解读出惯性而不必真的求特征值。
:::

::: freshman
<strong>正惯性指数 $p$ = 正平方项个数，负惯性指数 $q$ = 负平方项个数，二者之和 = 秩。</strong>关键结论：无论用哪种方法化标准形，$p$、$q$ 都唯一确定，不会变。所以判断「两个二次型/对称矩阵是否合同」，只要比较它们的 $p$ 和 $q$（或秩和 $p$）即可。注意配方法得到的系数不一定是特征值，但正负号个数和特征值法是一致的。
:::

<strong>定理：</strong>若二次型的矩阵秩为$r$，则$r=p+q$，可逆线性变换不改变正负惯性指数。

<strong>定理：</strong>两个二次型或实对称矩阵合同的充要条件是有相同的正负惯性指数，或有相同的秩及正负惯性指数。

<strong>例题：</strong>设$A=\left(\begin{array}{ccc}
    1 & 2 & 0 \\
    2 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)$，判断是否与$\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & -1
\end{array}\right)$合同。

解：第一种方法使用配方法，将实对称矩阵化为二次型进行配方，得到$f=(x_1+2x_2)^2-3x_2^2+x_3^2=y_1^2-3y_2^2+y_3^2$，$p=2$，$q=1$。

第二种方式使用特征值法，$\vert\lambda E-A\vert=0$，得到$\lambda_1=1$，$\lambda_2=3$，$\lambda_3=-1$，令$\xi=y$，$f=\lambda_1y_1^2+\lambda_2y_2^2+\lambda_3y_3^2=y_1^2+3y_2^2-y_3^2$，$p=2$，$q=1$。

注意：我们会发现$y$前面的系数是不一样的，因为通过配方法得到的系数不一定是特征值，而正交变换法或相似对角化的方法得到的一定是特征值。因为对于配方法，$x=Cy$，$f=(Cy)^TACy=y^TC^TACy=y^T\Lambda y$，这个$\Lambda$是合同的，不满足相似的要求，而对于正交变换$x=Qy$，$f=(Qy)^TAQy=y^TQ^TAQy=y^TQ^{-1}AQy=y^T\Lambda y$，因为$Q$选用的不仅是可逆矩阵$C$，更是正交矩阵，从而即合同又相似，从而得到的$\Lambda$是特征值。

因为有两个正系数1和一个负系数-1，根据惯性定理，所以与它合同。

## 正定二次型

### 定义

<strong>定义：</strong>$n$元二次型$f(x_1,x_2,\cdots,x_n)=x^TAx$，若任意$x=(x_1,x_2,\cdots,x_n)^T\neq0$均有$x^TAx>0$，则称$f$为<strong>正定二次型</strong>，对应矩阵$A$为<strong>正定矩阵</strong>。

若令一个正定二次型等于某个正数，则对于空间就是一个封闭曲面。

::: cs
<strong>正定矩阵是凸优化、协方差、核方法的「健康证明」。</strong>目标函数的 Hessian 正定 ⟺ 函数严格凸 ⟺ 有唯一全局极小，牛顿法、梯度下降才稳稳收敛；协方差矩阵正定意味着各维度无完全冗余、可逆，高斯分布良定义；核方法要求 Gram 矩阵半正定（Mercer 条件）才对应一个合法内积空间。判定上工程里几乎不算特征值，而用 Cholesky 分解 $A=LL^T$ 能否成功来判断正定（成功即正定），既快又稳，这正对应「$A=D^TD$」那条充要条件。
:::

::: freshman
<strong>正定 = 对任意非零 $x$，恒有 $x^TAx>0$（永远「朝上开口」）。</strong>类比一元的 $ax^2>0$ 需要 $a>0$。几何上正定二次型 $=$ 常数是个封闭椭球面。常用判定有三把好用的「尺子」：① 所有顺序主子式（左上角各阶行列式）都 $>0$；② 所有特征值都 $>0$；③ 配方后正惯性指数 $p=n$（全是正平方项）。任一成立即正定，考查时挑最好算的用。
:::

### 性质

$n$元二次型$f=x^TAx$正定的充要条件是：

- 对于任意$x\neq0$，有$x^TAx>0$。（定义）
- $f$的正惯性指数$p=n$，即所有系数全为正。
- 存在可逆矩阵$D$，使得$A=D^TD$。
- $A\simeq E$。
- $A$的特征值$\lambda_i>0$（$i=1,2,\cdots,n$）。
- $A$的全部顺序主子式均大于0。

若$C^TAC=E$，则$A=(C^T)^{-1}EC^{-1}=(C^{-1})^TC^{-1}=D^TD$。

设$A=(a_{ij})_{n\times n}$，则$\vert A_k\vert=\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1k} \\
    a_{21} & a_{22} & \cdots & a_{2k} \\
    \vdots & \vdots & \ddots & \vdots \\
    a_{k1} & a_{k2} & \cdots & a_{kk}
\end{array}\right|$称为$n$阶矩阵$A$的<strong>$k$阶顺序（左上角）主子式</strong>。

$n$元二次型$f=x^TAx$正定的必要条件是：

- $a_{ii}>0$（$i=1,2,\cdots,n$）。
- $\vert A\vert>0$。

### 判定

#### 具体型

1. 判定主子式是否全部大于0。
2. 求特征值是否全部大于0。
3. 配方法判定正惯性指数是否全为$n$。
4. 定义法，证明$\forall x\neq0$，$x^TAx>0$，即$f>0$。
5. 找到可逆矩阵$D$，使得$A=D^TD$。

主要使用前面三种方法。

<strong>例题：</strong>判别二次型$f(x_1,x_2,x_3)=2x_1^2+2x_2^2+2x_3^2+2x_1x_2+2x_1x_3+2x_2x_3$的正定性。

解：根据题目写出二次型矩阵：$A=\left(\begin{array}{ccc}
    2 & 1 & 1 \\
    1 & 2 & 1 \\
    1 & 1 & 2
\end{array}\right)$

第一种方法：2>0，$\left|\begin{array}{cc}
    2 & 1 \\
    1 & 2
\end{array}\right|>0$，$\vert A\vert>0$，所以正定。

第二种方法：$\vert\lambda E-A\vert=0$，所以$\lambda_1=4$，$\lambda_2=\lambda_3=1$，所以正定。

第三种方法：通过配方法，将$f=2\left(x_1+\dfrac{x_2}{2}+\dfrac{x_3}{2}\right)^2+\dfrac{3}{2}\left(x_2+\dfrac{1}{3}x_3\right)+\dfrac{4}{3}x_3^2$，$p=3$，所以正定。

第四种方法：将$f$进行配方，$f=(x_1+x_2)^2+(x_2+x_3)^2+(x_3+x_1)^2\geqslant0$，所以要证明$f>0$对于$\forall x\neq0$成立。

假设$f=0$，则$x_1+x_2=0$，$x_2+x_3=0$，$x_3+x_1=0$，则$x_1=x_2=x_3=0$，所以$x\neq0$时$f>0$。

第五种方法：将$f$进行配方，$f=(x_1+x_2)^2+(x_2+x_3)^2+(x_3+x_1)^2$

$=(x_1+x_2,x_2+x_3,x_3+x_1)(x_1+x_2,x_2+x_3,x_3+x_1)^T$

$=(x_1+x_2,x_2+x_3,x_3+x_1)\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    1 & 1 & 0 \\
    0 & 1 & 1
\end{array}\right)\left(\begin{array}{ccc}
    1 & 1 & 0 \\
    0 & 1 & 1 \\
    1 & 0 & 1
\end{array}\right)\left(\begin{array}{c}
    x_1 \\
    x_2 \\
    x_3
\end{array}\right)=x^TD^TDx$

$=x^TAx$，所以找到了这个$D$，从而正定。

#### 抽象型

对于抽象型二次型正定问题，首先要表明$A$是对称的，即$A^T=A$；基本的方法就是判定特征值$\lambda$是否全部为正。

<strong>定理：</strong>若$A$正定，则充要条件是$A^T$正定，$A^{-1}$正定，充分条件是$A^*$正定，即$A$正定则$A^*$正定，但是$A^*$正定不一定$A$正定。

证明：$\because$对称矩阵，所以$A^T=A$，所以$AA^T$等价，所以是充要条件。

若$A$特征值为$\lambda>0$，则$A^{-1}$的特征值$\dfrac{1}{\lambda}$也全为正，同理也可以反推回去，从而是充要条件。

若$A$特征值为$\lambda>0$，则$A^*$的特征值为$\dfrac{\vert A\vert}{\lambda_i}=\dfrac{\lambda_1\cdots\lambda_n}{\lambda_i}$，若$\lambda_i$全为正则可以推出$\dfrac{\vert A\vert}{\lambda_i}$为正，但是反之若$\dfrac{\vert A\vert}{\lambda_i}$为正，不能推出$\lambda_1\cdots\lambda_n$每一个都是正的。
