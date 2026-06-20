---
title: 向量代数与空间解析几何（习题）
---

# 向量代数与空间解析几何

## 空间解析几何

### 平面方程

### 直线方程

### 位置关系

### 空间曲线

#### 投影

### 空间曲面

## 场论初步

### 方向导数

### 梯度

### 散度与旋度

直接代入公式。

<strong>例题：</strong>计算向量场$u(x,y,z)=xy^2i+ye^xj+x\ln(1+z^2)k$在点$P(1,1,0)$的散度和旋度。

解：所以$u(x,y,z)=(P,Q,R)$，$P=xy^2$，$Q=ye^x$，$R=x\ln(1+z^2)$。

$\dfrac{\partial P}{\partial x}=y^2$，$\dfrac{\partial Q}{\partial y}=e^x$，$\dfrac{\partial R}{\partial z}=\dfrac{2zx}{1+z^2}$。

代入$P(1,1,0)$，得到散度$\textrm{div}\,\vec{u}=1+e$。

旋度$\overrightarrow{\textrm{rot}}\,\vec{u}=\left\vert\begin{array}{ccc}
    \vec{i} & \vec{j} & \vec{k} \\
    \dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\
    xy^2 & ye^x & x\ln(1+z^2)
\end{array}\right\vert=\dfrac{\partial x\ln(1+z^2)}{\partial y}\vec{i}+\dfrac{\partial xy^2}{\partial z}\vec{j}+\dfrac{\partial ye^x}{\partial x}\vec{k}-\dfrac{\partial xy^2}{\partial y}\vec{k}-\dfrac{\partial ye^x}{\partial z}\vec{i}-\dfrac{\partial x\ln(1+z^2)}{\partial x}\vec{j}=0+0+ye^x\vec{k}-2xy\vec{k}-0-\ln(1+z^2)\vec{j}=-\ln(1+z^2)\vec{j}+(ye^x-2xy)\vec{k}=(0,0,e-2)$。

::: freshman
<strong>一句话提示：</strong>散度套公式 $\operatorname{div}\vec u=\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}+\dfrac{\partial R}{\partial z}$（三个偏导相加，结果是个数）；旋度按行列式 $\begin{vmatrix}\vec i&\vec j&\vec k\\\partial_x&\partial_y&\partial_z\\P&Q&R\end{vmatrix}$ 展开（结果是个向量）。最后别忘了把点 $P(1,1,0)$ 的坐标代进去。
:::

::: cs
<strong>引导句：</strong>散度与旋度是向量场分析的核心算子：在流体仿真、电磁场求解里，散度刻画「源/汇」（某点是否在喷出或吸入），旋度刻画「环流/涡量」。数值计算中常用有限差分离散这两个算子，是计算流体力学（CFD）和图形学流体特效的基础。
:::

