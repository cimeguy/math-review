---
title: 相似
---

# 相似

## 特征值与特征向量

### 定义

设$A$是$n$阶矩阵，$\lambda$是一个数，若存在$n$维非零列向量$\xi\neq0$，使得$A\xi=\lambda\xi$，则$\lambda$是$A$的特征值，$\xi$是$A$的对应于特征值$\lambda$的特征向量。

::: cs
<strong>特征值/特征向量是 PCA、谱聚类、PageRank 等算法的引擎。</strong>$A\xi=\lambda\xi$ 的含义是：在 $\xi$ 这个方向上，矩阵 $A$ 的作用退化成单纯的「拉伸 $\lambda$ 倍」，没有旋转。主成分分析（PCA）就是求协方差矩阵的特征向量，取最大特征值对应的方向作为数据方差最大的主轴；Google 的 PageRank 把网页排名建模成转移矩阵最大特征值（=1）对应的特征向量；图的谱聚类用拉普拉斯矩阵的小特征值。工程上很少手算特征方程，而是用 QR 迭代、幂迭代（power iteration）等数值方法逼近。
:::

::: freshman
<strong>「特征」= 被矩阵作用后方向不变、只缩放的特殊向量。</strong>大多数向量经过矩阵 $A$ 变换后会改变方向，但特征向量是「钉死方向」的那些，$A$ 只把它拉长/压短 $\lambda$ 倍（$\lambda<0$ 则反向）。注意两点：特征向量必须非零（$\xi\neq 0$，否则任何 $\lambda$ 都成立没意义）；同一个 $\lambda$ 的特征向量乘任意非零常数还是特征向量，所以答案通常带一个任意系数 $k$。
:::

### 性质

#### 特征值性质

设$A=(a_{ij})_{n\times n}$，$\lambda_i$（$i=1,2,\cdots,n$）是$A$的特征值，则：

- $\sum\limits_{i=1}^n\lambda_i=\sum\limits_{i=1}^n a_{ii}=tr(A)$。主对角线元素和即矩阵的迹。
- $\prod\limits_{i=1}^n\lambda_i=\vert A\vert$。
- $f(A)\xi=f(\lambda)\xi$。
- $A^{-1}\xi=\dfrac{1}{\lambda}\xi$。
- $A^*\alpha=\dfrac{\vert A\vert}{\lambda}\xi$。

#### 特征向量性质

- $k$重特征值$\lambda$至多只有$k$个线性无关的特征向量。一共有$k$个特征向量。
- 若$\xi_1$和$\xi_2$是$A$的属于不同特征值$\lambda_1$和$\lambda_2$的特征向量，则$\xi_1$和$\xi_2$线性无关。
- 若$\xi_1$和$\xi_2$是$A$的属于同特征值$\lambda$的特征向量，则$k_1\xi_1+k_2\xi_2$（$k_1k_2$不同时为0）仍是$A$的属于特征值$\lambda$的特征向量。
- 若$A$可逆，则$A$、$A^{-1}$、$A^*$的特征向量相同。

证明性质二：利用定义法，首先$A\xi_1=\lambda_1\xi_1$，$A\xi_2=\lambda_2\xi_2$。

要证明两个特征向量线性无关，则证明$k_1\xi_1+k_2\xi_2=0$时$k_1=k_2=0$。

$Ak_1\xi_1+Ak_2\xi_2=k_1\lambda_1\xi_1+k_2\lambda_1\xi_2=0$。又$k_1\xi_1+k_2\xi_2=\lambda_1k_1\xi_1+\lambda_1k_2\xi_2=0$，

两式相减：$k_2(\lambda_2-\lambda_1)\xi_2=0$，且$\lambda_1\neq\lambda_2$，$\xi_2\neq0$，$\therefore k_2=0$。

代入$k_1\xi_1+k_2\xi_2=0$，即$k_1\xi_1=0$，又$\xi_1\neq0$，$\therefore k_1=0$。

#### 特征值与特征向量

- 若特征值不相等，则特征向量线性无关。
- 若特征值相等，则特征向量可能线性相关也可能线性无关。

性质一是因为特征向量的性质而来。从几何来理解，特征向量表示的是矩阵变换中只有伸缩变换没有旋转变换的方向向量，特征值是这个方向的伸缩系数，一个方向当然只有一个伸缩系数。

#### 运算性质

$\because\lambda\xi-A\xi=0$，$\therefore(\lambda E-A)\xi=0$，又$\xi\neq0$，$\therefore(\lambda E-A)x=0$有非零解。

从而$\lambda E-A$所表示的方阵线性相关，为降秩，从而$\vert\lambda E-A\vert=0$。

其中$n-r(\lambda E-A)$的值就是特征向量中自由变量的个数。

$\vert\lambda E-A\vert=0$也称为特征方程或是特征多项式，解出的$\lambda_i$就是特征值。

将$\lambda_i$代回原方程求解。即$(\lambda E-A)x=0$有非零解，齐次方程只有唯一零解和无穷非零解两种结果，所以这里求出来的就是无穷非零解，所以只用求出解的基础解系即可。

根据极大线性无关组解出通解就是$\xi$，非线性无关组的变量设为自由变量（不能被约束的）用来表示其他变量。

如果没有行阶梯型，则对于一列全是0的变量就是自由变量。

::: cs
<strong>「特征方程 $\vert\lambda E-A\vert=0$」在数值计算里基本不直接求根。</strong>对 $n\geqslant 5$，多项式没有求根公式，且直接展开特征多项式数值上极不稳定（系数对扰动敏感）。真实的数值库（LAPACK 等）求特征值用的是 QR 算法：反复做 QR 分解迭代让矩阵收敛到（拟）上三角，对角线即特征值。理解「$n-r(\lambda E-A)$ = 该特征值的几何重数 = 线性无关特征向量个数」很关键，它决定了能否对角化。
:::

::: freshman
<strong>求特征值就是解一个关于 $\lambda$ 的方程。</strong>从定义 $A\xi=\lambda\xi$ 移项得 $(\lambda E-A)\xi=0$，因为 $\xi\neq 0$（有非零解），所以系数行列式必须为零，即 $\vert\lambda E-A\vert=0$。解这个方程得到各 $\lambda$；再把每个 $\lambda$ 代回 $(\lambda E-A)x=0$ 解齐次方程组，求出的基础解系就是特征向量。多重根要全部写出，别漏。
:::

### 运算

#### 具体型

<strong>定理：</strong>若矩阵$A$为对角线矩阵，则特征值为对角线上元素。

<strong>定理：</strong>若$n$阶矩阵$A$行或列对应成比例，即$r(A)=1$，则$\lambda_1=\lambda_2=\cdots=\lambda_{n-1}=0$，$\lambda_n=tr(A)$。

注意：特征向量因为要求不为0，所以需要$k\neq0$。

注意：得到多重特征值时要全部写出，$\lambda_1=\lambda_2=\cdots=\lambda_n=\lambda$。

<strong>例题：</strong>求$A=\left(\begin{array}{ccc}
    2 & -2 & 0 \\
    -2 & 1 & -2 \\
    0 & -2 & 0
\end{array}\right)$的特征值与特征向量。

$\vert\lambda E-A\vert=\left|\begin{array}{ccc}
    \lambda-2 & 2 & 0 \\
    2 & \lambda-1 & 2 \\
    0 & 2 & \lambda
\end{array}\right|=(\lambda-2)(\lambda-1)\lambda-4\lambda-4(\lambda-2)=\lambda^3-3\lambda^2-6\lambda+8=(\lambda+2)(\lambda-1)(\lambda-4)=0$。

$\therefore\lambda_1=-2$，$\lambda_2=1$，$\lambda=4$。

当计算$\vert\lambda E-A\vert$时往往难点就是从多项式中解出$\lambda$，对于$f(\lambda)=a_k\lambda^k+\cdots+a_1\lambda+a_0=0$，可以使用试根法：

1. 若$a_0=0$，$\lambda=0$就是其根。
2. 若$a_k+\cdots+a_1+a_0=0$，$\lambda=1$就是其根。
3. 若$a_0+a_2+\cdots+a_{2k}=a_1+a_3\cdots+a_{2k-1}$，$\lambda=-1$就是其根。
4. 若$a_k=1$，且系数都是整数，则有理根是整数，且均为$a_0$的因子。

对于第四个，如$\lambda^3-4\lambda^2+3\lambda+2=0$，2的因子为$\pm1$和$\pm2$，分别代入得到一根为2。

#### 抽象型

1. 利用定义，寻找$A\xi=\lambda\xi$，$\xi\neq0$，$\lambda$是$A$的特征值，$\xi$是$A$属于$\lambda$的特征向量。
2. 根据$\vert\lambda E-A\vert=0$计算出对应的$\lambda$值，再计算$\xi$的值。

| 矩阵 | $A$ | $kA$ | $A^k$ | $f(A)$ | $A^{-1}$ | $A^*$ | $P^{-1}AP$ | $A^T$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 特征值 | $\lambda$ | $k\lambda$ | $\lambda^k$ | $f(\lambda)$ | $\lambda^{-1}$ | $\vert A\vert/\lambda$ | $\lambda$ | $\lambda$ |
| 特征向量 | $\xi$ | $\xi$ | $\xi$ | $\xi$ | $\xi$ | $\xi$ | $P^{-1}\xi$ | 无关 |

<strong>例题：</strong>设$A$为$n$阶矩阵，且$A^2=A$（此时$A$就是幂等矩阵）。

(1)求$A$的特征值可能的取值。

(2)证明$E+A$是可逆矩阵。

(1)解：$\because A^2=A$，$\therefore f(A)=A^2-A=0$，$f(\lambda)=\lambda^2-\lambda=0$，$\lambda_1=0$，$\lambda_2=1$。

值得注意的是这里求的$\lambda$是可能的取值，因为不同的矩阵特征值不同，只有通过$\vert\lambda E-A\vert=0$的值才是真实的特征值。

## 相似理论

特征值和特征向量应用于矩阵的相似。

### 矩阵相似

#### 定义

<strong>定义：</strong>设$A,B$是两个$n$阶方阵，若存在$n$阶可逆矩阵$P$，使得$P^{-1}AP=B$，则称$A$相似于$B$，记为$A\sim B$。

其实就是对矩阵进行初等变换。

::: cs
<strong>相似 = 同一个线性变换在不同基（坐标系）下的两个矩阵。</strong>$P^{-1}AP=B$ 里的 $P$ 是基变换矩阵，$A$ 和 $B$ 描述的是同一个变换，只是「看的角度」不同。所以相似矩阵共享一切与坐标无关的内在量：特征值、行列式、迹、秩、特征多项式都相同（但反过来这些都相同不一定相似）。在计算机图形学、机器人学里，换参考系做坐标变换、把矩阵化到便于计算的形式（如对角形）本质都是相似变换。
:::

::: freshman
<strong>相似的判定别只看表面，要抓「不变量」。</strong>两个矩阵相似，则迹（对角线之和）、行列式、秩、特征值都必须对应相等——这是快速排除「不相似」的常用手段：只要有一个不等就肯定不相似。但要记住这些只是必要条件，全相等也未必相似。最特殊也最有用的相似目标就是对角矩阵 $\Lambda$，因为它最好算。
:::

#### 性质

相似的性质：

1. 反身性：$A\sim A$。
2. 对称性：若$A\sim B$，则$B\sim A$。
3. 传递性：若$A\sim B$，$B\sim C$，则$A\sim C$。

相似与其他部分的关系。

- 若$A\sim B$，$r(A)=r(B)$，$\vert A\vert=\vert B\vert$，$\vert\lambda E-A\vert=\vert\lambda E-B\vert$，$tr(A)=tr(B)$，$AB$具有相同的特征值。但是反之不能推出。
- 若$A\sim B$，$AB\sim BA$，$A^2=B^2$。
- 若$A\sim B$，$A^m\sim B^m$，$f(A)\sim f(B)$。
- 若$A\sim B$，且$A$可逆，则$A^{-1}\sim B^{-1}$，$f(A^{-1})\sim f(B^{-1})$。
- 若$A\sim B$，$A^T\sim B^T$，$A^*\sim B^*$。

### 可逆矩阵相似对角化

#### 定义

<strong>定义：</strong>设$n$阶矩阵$A$，若存在$n$阶可逆矩阵$P$，使得$P^{-1}AP=\Lambda$，其中$\Lambda$为对角矩阵（纯量阵，即对角线元素不全为0，其他元素全为0），则称$A$可<strong>相似对角化</strong>，记为$A\sim\Lambda$，称$\Lambda$是$A$的<strong>相似标准形</strong>。

为什么要选择$\Lambda$？，因为对角矩阵计算非常简单，只需要对对角线元素进行运算就可以了。

::: cs
<strong>对角化 $A=P\Lambda P^{-1}$ 让「矩阵的幂/函数」瞬间可算。</strong>$A^k=P\Lambda^k P^{-1}$，而 $\Lambda^k$ 只是把对角元各自 $k$ 次方——这正是马尔可夫链算稳态、线性递推（如斐波那契）求通项、求解线性微分方程组 $\dot x=Ax$（解为 $e^{At}=Pe^{\Lambda t}P^{-1}$）的核心技巧。机器学习里反复出现的矩阵幂、矩阵指数、谱范数都依赖它。不能对角化时则退而用 Jordan 标准形或更稳的 SVD。
:::

::: freshman
<strong>相似对角化 = 找一组「好基」让矩阵变成对角阵。</strong>能不能对角化的判据：$n$ 阶矩阵要有 $n$ 个线性无关的特征向量，等价于「每个 $k$ 重特征值都恰好有 $k$ 个线性无关特征向量」。充分条件好记：$n$ 个互不相同的特征值，或 $A$ 是实对称矩阵，必能对角化。步骤就是求出全部特征值与特征向量，把特征向量拼成 $P$，则 $P^{-1}AP=\Lambda$。
:::

#### 对角化条件

$\because P^{-1}AP=\Lambda$，$AP=P\Lambda$，将$P$拆解为列向量组合：

$A(\xi_1,\xi_2,\cdots,\xi_n)=(\xi_1,\xi_2,\cdots,\xi_n)\left(\begin{array}{cccc}
    \lambda_1 \\
     & \lambda_2 \\
     & & \ddots \\
     & & & \lambda_n
\end{array}\right)$

$(A\xi_1,A\xi_2,\cdots,A\xi_n)=(\lambda_1\xi_1,\lambda_2\xi_2,\cdots,\lambda_n\xi_n)$，$A\xi_i=\lambda_i\xi_i$，$i=1,2,\cdots,n$。

由于$P$可逆，从而$\xi$线性无关，$\xi\neq0$，$\xi$为特征向量，$\lambda$是特征值。

$A\sim\Lambda$的充要条件是：①$A$有$n$个线性无关的特征向量；②$A$对应每个$k_i$重特征值都有$k_i$个线性无关的特征向量。

$A\sim\Lambda$的充分条件是：①$n$阶矩阵$A$有$n$个不同的特征值；②$A$为实对称方阵。（$A$可相似对角化不能反推这两个结论）

<strong>例题：</strong>判断$A=\left(\begin{array}{ccc}
    1 & -2 & 1 \\
    2 & -4 & 2 \\
    1 & -2 & 1
\end{array}\right)$是否可以相似对角化。

解：因为$A$，对应行成比例，所以$\lambda_1=\lambda_2=0$，$\lambda_3=1-4+1=-2$。

有两个不同的特征值，无法判断有多少个不同的特征向量，将特征值代回到$(\lambda E-A)x=0$。首先代入0：

$(0E-A)x=0$，$Ax=0$，$\left(\begin{array}{ccc}
    1 & -2 & 1 \\
    2 & -4 & 2 \\
    1 & -2 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & -2 & 1 \\
    0 & 0 & 0 \\
    0 & 0 & 0
\end{array}\right)$，$s=n-r=2$，所以有两个基础解系向量。

所以一共有三个线性无关的特征向量，从而可以相似对角化。

#### 步骤

1. 求出$A$的所有特征值$\lambda$。
2. 求出$A$的所有$\lambda$的特征向量$\xi$。
3. 令$P=(\xi_1,\xi_2,\cdots,\xi_n)$，则$P^{-1}AP=\Lambda$。（$\xi$线性无关，$\vert P\vert\neq0$，$P$可逆）

<strong>例题：</strong>设$A=\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)$，求可逆矩阵$P$，使得$P^{-1}AP=\Lambda$。

解：$\vert\lambda E-A\vert=\left|\begin{array}{ccc}
    \lambda-2 & -2 & 2 \\
    2 & \lambda+5 & -4 \\
    -2 & -4 & \lambda+5
\end{array}\right|=0$，$(\lambda-1)^2(\lambda-10)=0$。

$\therefore\lambda_1=\lambda_2=1$，$\lambda_3=10$。

当$\lambda_1=\lambda_2=1$时，$(E-A)x=0$，$\left|\begin{array}{ccc}
    -1 & -2 & 3 \\
    2 & 6 & -4 \\
    -2 & -4 & 6
\end{array}\right|$，$\xi_1=(-2,1,0)^T$，$\xi_2=(2,0,1)^T$。同理代入$\lambda_3=10$，$(10E-A)x=0$，$\xi_3=(1,2,-2)^T$。

令$P=(\xi_1,\xi_2,\xi_3)=\left(\begin{array}{ccc}
    -2 & 2 & 1 \\
    1 & 0 & 2 \\
    0 & 1 & -2
\end{array}\right)$，使得$P^{-1}AP=\left(\begin{array}{ccc}
    1 \\
     & 1 \\
     & & 10
\end{array}\right)$。

### 实对称矩阵相似对角化

由相似对角化的充分条件可知，实对称矩阵必然可以相似对角化。

#### 正交

<strong>定义：</strong>若$\alpha=(a_1,a_2,\cdots,a_n)$，$\beta=(b_1,b_2,\cdots,b_n)$，则内积$(\alpha,\beta)=a_1b_1+a_2b_2+\cdots+a_nb_n$。

所以内积是一个数值。

单位化是保持向量方向不变，将其长度化为1。

正交化是指将线性无关向量系转化为正交系的过程。

#### 施密特正交化

将一个线性无关向量组变为一个标准正交向量组。

对于线性无关向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$，令$\beta_1=\alpha_1$，$\beta_2=\alpha_2-\dfrac{<\alpha_2,\beta_1>}{<\beta_1,\beta_1>}\beta_1$，$\beta_3=\alpha_3-\dfrac{<\alpha_3,\beta_1>}{<\beta_1,\beta_1>}\beta_1-\dfrac{<\alpha_3,\beta_2>}{<\beta_2,\beta_2>}\beta_2$，$\cdots$，$\beta_n=\alpha_n-\dfrac{<\alpha_n,\beta_1>}{<\beta_1,\beta_1>}\beta_1-\dfrac{<\alpha_n,\beta_2>}{<\beta_2,\beta_2>}\beta_2-\cdots-\dfrac{<\alpha_n,\beta_{n-1}>}{<\beta_{n-1},\beta_{n-1}>}\beta_{n-1}$。其中$<n,n>$代表$n,n$的内积。

最后单位化：$\gamma_i=\dfrac{\beta_i}{\Vert\beta_i\Vert}$。

::: cs
<strong>施密特正交化就是 QR 分解的数学原型。</strong>把矩阵 $A$ 的列做 Gram-Schmidt 得到标准正交基，正好给出 $A=QR$（$Q$ 列正交、$R$ 上三角）。QR 分解是最小二乘、求特征值（QR 迭代）的基础工具。不过经典 Gram-Schmidt 数值上不稳定（正交性会因舍入误差丢失），实践中用「改进版 MGS」或 Householder 变换来做，这是数值线性代数的经典话题。
:::

::: freshman
<strong>正交化把「线性无关但歪斜」的向量组掰成互相垂直的。</strong>核心操作是「减投影」：$\beta_2=\alpha_2-\dfrac{<\alpha_2,\beta_1>}{<\beta_1,\beta_1>}\beta_1$，即从 $\alpha_2$ 里扣掉它在 $\beta_1$ 方向上的分量，剩下的就垂直于 $\beta_1$。逐个这样减掉前面所有已得方向上的投影，最后再除以自身长度（单位化）即可。内积 $<\alpha,\beta>$ 算出来是一个数，别和向量搞混。
:::

#### 定义

<strong>定义：</strong>$A^T=A$则$A$就是对称矩阵，若$A$的元素都是实数，则$A$是实对称矩阵。

- $A$是实对称矩阵，则$A$的特征值是实数，特征向量是实向量。
- $A$是实对称矩阵，则其属于不同特征值的特征向量相互正交（线性无关）。
- $A$是实对称矩阵，必然相似于对角矩阵，必与$n$个线性无关的特征向量$\xi_1,\xi_2,\cdots,\xi_n$，即必有可逆矩阵$P=[\xi_1,\xi_2,\cdots,\xi_n]$使得$P^{-1}AP=\Lambda$，且存在正交矩阵$Q$，使得$Q^{-1}AQ=Q^TAQ=\Lambda$，所以$A$与$\Lambda$正交相似。（正交：$A^TA=E$）

::: cs
<strong>实对称矩阵必可正交对角化，这就是「谱定理」（spectral theorem）。</strong>它保证 $A=Q\Lambda Q^T$，特征值全为实数、不同特征值的特征向量自动正交。机器学习里的协方差矩阵、核矩阵、图拉普拉斯矩阵都是实对称（半正定）的，PCA 之所以能拿到一组正交主成分方向，根子就在这里。它也是 SVD 的特例基础（$A^TA$、$AA^T$ 实对称）。数值上对称矩阵有专门更快更稳的特征分解算法（如对称 QR、分治法）。
:::

::: freshman
<strong>实对称矩阵（$A^T=A$ 且元素为实数）有三条「免费福利」。</strong>一是特征值一定是实数（不会冒出虚数）；二是属于不同特征值的特征向量天生互相正交；三是一定能对角化。所以求正交矩阵 $Q$ 的流程多一步：同一重特征值内的特征向量要先做施密特正交化，再把所有特征向量单位化，最后拼成 $Q$，此时 $Q^{-1}=Q^T$，计算更省事。
:::

证明性质二：已知实对称矩阵$A^T=A$。

令$Ax_1=\lambda_1x_1$，$Ax_2=\lambda_2x_2$，$\lambda_1\neq\lambda_2$。对于第一个式子左乘$x_2^T$：

$x_2^TAx_1=x_2^T\lambda_1x_1$，$x_2^TA^Tx_1=\lambda_1x_2^Tx_1$，$(Ax_2)^Tx_1=\lambda_1x_2^Tx_1$，代入$Ax_2=\lambda_2x_2$：

$(\lambda_2x_2)^Tx_1=\lambda_1x_2^Tx_1$，$\lambda_2x_2^Tx_1=\lambda_1x_2^Tx_1$，$(\lambda_2-\lambda_1)x_2^Tx_1=0$，$x_2^Tx_1=0$。

即$(x_2,x_1)=0$，从而$x_1$与$x_2$正交。

#### 步骤

对于实对称矩阵，一定存在$P$，所以一般而言还会考求正交单位化的$Q$，步骤如下：

1. 求出$A$的所有特征值$\lambda$。
2. 求出$A$的所有$\lambda$的特征向量$\xi$。
3. 将$(\xi_1,\xi_2,\cdots,\xi_n)$正交化、单位化为$(\eta_1,\eta_2,\cdots,\eta_n)$。
4. 令$Q=(\eta_1,\eta_2,\cdots,\eta_n)$，则$Q^{-1}AQ=Q^TAQ=\Lambda$。

<strong>例题：</strong>设$A=\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)$，求正交矩阵$Q$，使得$Q^{-1}AQ=\Lambda$。

解：这个题基本上跟上面的例题一致，只是将可逆矩阵改成了正交矩阵。

所以得到三个特征向量：$\xi_1=(-2,1,0)^T$，$\xi_2=(2,0,1)^T$，$\xi_3=(1,2,-2)^T$。

实对称矩阵不同特征值的特征向量必然相互正交，从而$\xi_1\perp\xi_3$，$\xi_2\perp\xi_3$。

而$\xi_1$与$\xi_2$特征值相同从而不一定正交，$(\xi_1,\xi_2)=-4\neq0$，所以并不正交。

令$\eta_1=\xi_1=(-2,1,0)^T$，$\eta_2=\xi_2-\dfrac{(\xi_2,\eta_1)}{(\eta_1,\eta_1)}\eta_1=(2,0,1)^T-\dfrac{-4}{5}(-2,1,0)^T$。

$\therefore\eta_2=\left(\dfrac{2}{5},\dfrac{4}{5},1\right)^T$，取$\eta_2=(2,4,5)^T$，$\eta_1=(-2,1,0)^T$，$\eta_3=\xi_3=(1,2,-2)^T$。

单位化$\eta_1'=\dfrac{\sqrt{5}}{5}(-2,1,0)^T$，$\eta_2'=\dfrac{\sqrt{5}}{15}(2,4,5)^T$，$\eta_3'=\dfrac{1}{3}(1,2,-2)^T$。

令$Q=(\eta_1',\eta_2',\eta_3')$，使得$Q^{-1}AQ=Q^TAQ=\Lambda$。
