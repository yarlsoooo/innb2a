# 第六讲 向量空间

**COMP1046 — 计算机科学家的数学**

Dr. Ferrante Neri / Dr. Tony Bellotti / Dr. Alan Chong

> 本文档是讲义 *Lecture 6 - Vector Spaces* 的中文翻译，按原讲义顺序编排。数学符号、公式与矩阵保持原样；原文中的图形在此以文字说明。页面编号指原讲义页码。

---

## 学习目标（第 1 页）

学完本讲后，我们将掌握：

- 向量空间（Vector Spaces）
- 线性无关（Linear Independence）
- 张成与子空间（Span and Subspace）

本讲参考：

- D. Margalit, J. Rabinoff, B. Williams, U. Buchholtz, *Interactive Linear Algebra: UoN Edition*, <https://ulrikbuchholtz.dk/ila>
- Carl D. Meyer, *Matrix Analysis and Linear Algebra*.

---

## 向量空间（Vector Spaces）

### 域（Fields，第 3–5 页）

我们首先非常简要地介绍域的公理理论，它是抽象向量空间概念的基础。下面给出域的现代代数定义。

**定义（交换环）** 交换环是一个六元组 $(\Lambda,+,\cdot,-,0,1)$，由集合 $\Lambda$、两个二元运算 $+,\cdot:\Lambda\times\Lambda\to\Lambda$、一个一元运算 $-\colon\Lambda\to\Lambda$ 以及两个常数 $0,1\in\Lambda$ 组成，并且对任意 $\lambda,\mu,\nu\in\Lambda$ 满足下列定律：

$$
\begin{aligned}
(\lambda+\mu)+\nu &= \lambda+(\mu+\nu) && (a1)\\
\lambda+0 &= \lambda && (a2)\\
\lambda+\mu &= \mu+\lambda && (a3)\\
\lambda+(-\lambda) &= 0 && (a4)\\
(\lambda\mu)\nu &= \lambda(\mu\nu) && (m1)\\
\lambda 1 &= \lambda && (m2)\\
\lambda\mu &= \mu\lambda && (m3)\\
\lambda(\mu+\nu) &= \lambda\mu+\lambda\nu && (am)
\end{aligned}
$$

**定义（域）** 域是满足以下条件的交换环：其中每个非零元素 $\lambda$ 都有逆元，即存在元素 $\lambda^{-1}$ 满足 $\lambda\lambda^{-1}=\lambda^{-1}\lambda=1$。

注意：其他恒等式，例如 $1\lambda=\lambda$、$(\lambda+\mu)\nu=\lambda\nu+\mu\nu$ 以及 $0\lambda=0$，对所有 $\lambda,\mu,\nu\in\Lambda$ 都可以证明。例如，最后一个可如下推出：$0\lambda=(0+0)\lambda=0\lambda+0\lambda$，再结合 (a4)。

小知识：实数与复数是域的主要例子。

域中的运算为：$+$（加法）、$\cdot$（乘法）、$-$（取负）。结合律：(a1) 与 (m1)。交换律：(a3) 与 (m3)。分配律：(am)。关于单位元的定律：(a2) 与 (m2)。

注意：为了非常精确，我们使用 $(\Lambda,+_\Lambda,\cdot_\Lambda,-_\Lambda,0_\Lambda,1_\Lambda)$ 来表示这些运算和常数，以区别于通常的运算。

### 向量空间的定义（第 6–8 页）

现在给出抽象向量空间的定义。

**定义（向量空间）** 域 $\Lambda$ 上的向量空间是一个五元组 $(V,+,\cdot,-,0)$，由集合 $V$、二元运算 $+:V\times V\to V$ 与 $\cdot:\Lambda\times V\to V$、一元运算 $-\colon V\to V$ 以及常数 $0\in V$ 组成，并且对任意 $x,y,z\in V$ 和 $\lambda,\mu\in\Lambda$ 满足下列定律：

$$
\begin{aligned}
(x+y)+z &= x+(y+z) && (a1)\\
x+0 &= x && (a2)\\
x+y &= y+x && (a3)\\
x+(-x) &= 0 && (a4)\\
(\lambda\mu)x &= \lambda(\mu x) && (v1)\\
\lambda(x+y) &= \lambda x+\lambda y && (v2)\\
(\lambda+\mu)x &= \lambda x+\mu x && (v3)\\
1x &= x && (v4)
\end{aligned}
$$

注意：两条封闭性——向量加法和标量乘法——来自两个相应二元运算 $+$ 与 $\cdot$ 的定义。例如，$+:V\times V\to V$ 意味着加法封闭，即对任意 $x,y\in V$ 都有 $x+y\in V$。类似地，$\cdot:\Lambda\times V\to V$ 意味着对任意 $\lambda\in\Lambda$ 和 $x\in V$ 都有 $\lambda x\in V$。

**例（第 8 页）**

- 交换律 (a3) 的例子：

$$
\begin{pmatrix}2\\3\\1\end{pmatrix}
+\begin{pmatrix}0\\-1\\2\end{pmatrix}
=\begin{pmatrix}0\\-1\\2\end{pmatrix}
+\begin{pmatrix}2\\3\\1\end{pmatrix}
=\begin{pmatrix}2\\2\\3\end{pmatrix}.
$$

- 分配律 (v2) 的例子：

$$
2\left(
\begin{pmatrix}1.5\\3\\-1.5\end{pmatrix}
+\begin{pmatrix}0\\-1.5\\2\end{pmatrix}
\right)
=2\begin{pmatrix}1.5\\3\\-1.5\end{pmatrix}
+2\begin{pmatrix}0\\-1.5\\2\end{pmatrix}
=\begin{pmatrix}3\\3\\1\end{pmatrix}.
$$

### 向量子空间（Vector Subspace，第 9–19 页）

我们先回顾子集的概念。

**定义（子集）** $\mathbb{R}^n$ 的子集是 $\mathbb{R}^n$ 中任意一组点的集合。

**例** 以原点为圆心、半径为 $r^2$ 的圆

$$C=\{(x,y)\in\mathbb{R}^2:x^2+y^2=r^2\}$$

是 $\mathbb{R}^2$ 的一个子集。

向量子空间是向量空间的一个子集，并额外具有三条性质。

**定义（子空间）** $\mathbb{R}^n$ 的子空间是满足以下条件的子集 $V\subseteq\mathbb{R}^n$：

1. **非空性：** 零向量在 $V$ 中。
2. **加法封闭：** 如果 $u,v\in V$，那么 $u+v\in V$。
3. **标量乘法封闭：** 如果 $c\in\mathbb{R}$ 且 $v\in V$，那么 $cv\in V$。

注意：考虑域 $\Lambda$ 上向量空间 $V$ 的非空子集 $S\subseteq V$。如果 $S$ 也是域 $\Lambda$ 上的向量空间，那么它是一个子空间。

**例（第 11 页）** 平凡的例子：

- 集合 $\mathbb{R}^n$ 是它自身的子空间。
- 只含零向量的集合 $\{0\}$ 是 $\mathbb{R}^n$ 的子空间。

反例：

- 对任意 $r>0$，圆 $C$ 都不是子空间。它不满足第一条性质，即它不包含零向量。

**例（第 12 页，图形例子）** 经过原点的直线 $L$ 是子空间。它满足全部三条性质，即它包含零向量，并且对加法和标量乘法封闭。

**例（第 13 页，另一个图形例子）** 经过原点的平面 $P$ 是子空间。它包含零向量；$P$ 中两个向量之和仍在 $P$ 中；$P$ 中任意向量的标量倍也仍在 $P$ 中。

**例（第 14 页，图形反例）** $\mathbb{R}^2$ 的第一象限不是子空间。它包含原点，并且对加法封闭，但对标量乘法（乘以负数）不封闭。

**例（第 15–17 页）** 考虑 $\mathbb{R}^3$ 的如下子集：

$$U=\{(x,y,z)\in\mathbb{R}^3:3x+4y-5z=0\}.$$

证明 $U$ 也是 $\mathbb{R}^3$ 的向量子空间。

首先，零向量 $(0,0,0)$ 属于 $U$，注意 $3(0)+4(0)-5(0)=0$。

其次，我们需要证明加法封闭。考虑 $U$ 中任意两个向量 $u=(x_1,y_1,z_1)$、$v=(x_2,y_2,z_2)$，它们分别满足

$$3x_1+4y_1-5z_1=0,\qquad 3x_2+4y_2-5z_2=0.$$

两向量之和为 $u+v=(x_1+x_2,y_1+y_2,z_1+z_2)$。注意到

$$
\begin{aligned}
3(x_1+x_2)+4(y_1+y_2)-5(z_1+z_2)
&=(3x_1+4y_1-5z_1)+(3x_2+4y_2-5z_2)\\
&=0+0=0.
\end{aligned}
$$

这意味着对任意 $u,v\in U$，都有 $u+v\in U$。

第三，我们需要证明标量乘法封闭。考虑 $U$ 中任意向量 $u=(x,y,z)$，满足 $3x+4y-5z=0$，以及任意标量 $\lambda\in\mathbb{R}$。注意到对 $\lambda u=(\lambda x,\lambda y,\lambda z)$，

$$
3\lambda x+4\lambda y-5\lambda z=\lambda(3x+4y-5z)=\lambda(0)=0.
$$

这意味着对任意 $\lambda\in\mathbb{R}$ 和任意 $u\in U$，都有 $\lambda u\in U$。三条性质均满足，因此可以断定子集 $U$ 是 $\mathbb{R}^3$ 的向量子空间。事实上，$3x+4y-5z=0$ 正是 $\mathbb{R}^3$ 中过原点的一张平面的隐式方程。

**练习（课后）** 考虑向量空间 $\mathbb{R}^2$ 的如下子集：

$$V=\{(x,y)\in\mathbb{R}^2:x+2y>1\},\qquad W=\{(x,y)\in\mathbb{R}^2:2x=y\}.$$

判断它们是否为向量子空间。提示：根据它们的几何性质（即关于集合元素必须满足的性质的描述），你应当能够很快判断出 $V$ 不是向量子空间，而 $W$ 是向量子空间。

**向量空间（注记，第 19 页）**

- 注意：如果 $S$ 是向量空间 $V$ 的子集，那么性质 (a1)、(a3)、(v1)、(v2)、(v3)、(v4) 都会被继承。事实上，除 (v4) 外，这些性质就是向量加法和标量乘法的结合律、交换律与分配律。
- 向量加法和标量乘法的两条封闭性实际上蕴含 (a2) 和 (a4)。
- 标量乘法的封闭性意味着对任意 $x\in S$，有 $(-1)x=-x\in S$。结合向量加法的封闭性，它们蕴含 (a4)，即 $x+(-x)=0\in S$。
- 向量加法的封闭性与 (a4) 蕴含 (a2)。
- 因此，实际上只需检查两个运算的封闭性以及非空性。

---

## 线性无关（Linear Independence）

### 几何性质与解释（第 21 页）

前面，我们描述了向量空间和子空间的性质。我们已经有了子空间的例子和反例，其中一些可以几何地描述，例如在 $\mathbb{R}^2$ 中。

为了更好地理解它们，从几何性质的角度来思考可能更有帮助：

（图中由方程 $x+3y+z=0$ 给出一个平面。）

特别地，子空间与张成是同一回事，只是例如在上面的图形例子中，我们并没有明确写出一组张成向量。

### 齐次方程组的解集（第 22 页）

为了建立子空间与张成之间关系的“图景”，我们从目前已知的内容出发，即：子空间是齐次方程组 $Ax=0$ 的解集。

小知识：$\mathbb{R}^2$ 中只含零向量的集合 $\{0\}$ 是 $\mathbb{R}^2$ 的子空间。

我们考虑包含非平凡解的线性方程组的解集。我们需要的是一种方法，把以隐式方式定义的子空间描述成显式的、包含向量的参数形式。

### 参数形式与自由变量（第 23–28 页）

在描述具体步骤（“配方”）之前，先做一些准备。

**定义（自由变量）** 考虑变量为 $x_1,x_2,\ldots,x_n$ 的相容方程组。设 $E$ 是该方程组增广矩阵 $A$ 的一个行阶梯形。如果 $x_i$ 在 $E$ 中对应的列不是主元列，则称 $x_i$ 为自由变量。

回顾：相容意味着方程组有一个或多个解。

**例（第 24 页）** 例如，考虑经行化简后的以下矩阵：

$$
\begin{pmatrix}
1 & \star & 0 & \star & \star\\
0 & 0 & 1 & \star & \star
\end{pmatrix}.
$$

自由变量是 $x_2$ 和 $x_4$。增广列不是自由列，因为它不对应任何变量。

**例（第 25–27 页）** 考虑线性方程组（注意：它是非齐次的，因为右端项非零）：

$$
\begin{cases}
2x+y+12z=1,\\
x+2y+9z=-1.
\end{cases}
$$

对其增广矩阵作行化简：

$$
\left(\begin{array}{ccc|c}
2&1&12&1\\
1&2&9&-1
\end{array}\right)
\xrightarrow{R_1\leftrightarrow R_2}
\left(\begin{array}{ccc|c}
1&2&9&-1\\
2&1&12&1
\end{array}\right)
\xrightarrow{R_2=R_2-2R_1}
\left(\begin{array}{ccc|c}
1&2&9&-1\\
0&-3&-6&3
\end{array}\right).
$$

（第一步 $R_1\leftrightarrow R_2$ 为可选步骤；第二步 $R_2=R_2-2R_1$ 为“Step 1c”。）

接下来：

$$
\left(\begin{array}{ccc|c}
1&2&9&-1\\
0&-3&-6&3
\end{array}\right)
\xrightarrow{R_2=R_2\div(-3)}
\left(\begin{array}{ccc|c}
1&2&9&-1\\
0&1&2&-1
\end{array}\right)
\xrightarrow{R_1=R_1-2R_2}
\left(\begin{array}{ccc|c}
1&0&5&1\\
0&1&2&-1
\end{array}\right).
$$

（分别为“Step 2b”和“Step 2c”。）

这对应于方程组

$$
\begin{cases}
x+5z=1,\\
y+2z=-1.
\end{cases}
$$

注意，$z$ 可以取任意值。因此，$z$ 是该（对应的行化简）方程组的自由变量。

把方程组写成参数形式很直接：把所有常数和自由变量移到方程的右边。对于本例，参数形式为

$$
\begin{cases}
x=1-5z,\\
y=-1-2z,\\
z=z,
\end{cases}
\qquad z\text{ 为任意实数}.
$$

这也可以表示成参数化方程：

$$
(x,y,z)=(1-5z,\,-1-2z,\,z),\qquad z\text{ 为任意实数}.
$$

**图（第 28 页）** 对于这个方程组，原方程组的每一行方程都给出 $\mathbb{R}^3$ 中一张平面的隐式方程。这些平面的交集给出 $\mathbb{R}^3$ 中的一条直线。

### 求参数向量形式的步骤（第 29–30 页）

现在给出求齐次线性方程组参数向量形式的方法（因为它的解集对应于向量子空间）。

设 $A$ 是 $m\times n$ 矩阵。假设齐次方程 $Ax=0$ 中的自由变量为 $x_3$、$x_6$ 和 $x_8$。

1. 求 $A$ 的简化行阶梯形（RREF）。
2. 写出解集的参数形式，其中包括冗余方程 $x_3=x_3$、$x_6=x_6$、$x_8=x_8$。按顺序写出所有 $x_i$ 的方程。
3. 把这些方程写成一个向量方程：把 $x_3$、$x_6$、$x_8$ 的系数分别组成向量 $v_3$、$v_6$、$v_8$。

于是 $Ax=0$ 的解可表示为

$$x=x_3v_3+x_6v_6+x_8v_8,$$

其中 $v_3,v_6,v_8$ 是 $\mathbb{R}^n$ 中的某些向量，$x_3,x_6,x_8$ 是任意标量。这称为解的参数向量形式（parametric vector form）。

在这种情况下，解集可以写成

$$\operatorname{Span}\{v_3,v_6,v_8\}.$$

### 解集示例（第 31–34 页）

**例** 求 $Ax=0$ 解集的参数向量形式，其中

$$A=\begin{pmatrix}1&-1&2\\-2&2&-4\end{pmatrix}.$$

回顾：由于 $b=0$，我们可以直接进行行化简而不需要增广：

$$
\begin{pmatrix}1&-1&2\\-2&2&-4\end{pmatrix}
\xrightarrow{\text{RREF}}
\begin{pmatrix}1&-1&2\\0&0&0\end{pmatrix}.
$$

这对应于单个方程

$$x_1-x_2+2x_3=0,$$

它是 $\mathbb{R}^3$ 中一张平面的隐式方程形式。

**例（第 32 页）** 将其写成参数形式：

$$
\begin{cases}
x_1=x_2-2x_3,\\
x_2=x_2,\\
x_3=x_3.
\end{cases}
$$

接下来，把它表示成一个向量方程：

$$
x=\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}
=x_2\begin{pmatrix}1\\1\\0\end{pmatrix}
+x_3\begin{pmatrix}-2\\0\\1\end{pmatrix}.
$$

这就是解集的参数向量形式。

**例（第 33 页）** 由于 $x_2$ 和 $x_3$ 是自由变量，这说明解集是向量

$$\begin{pmatrix}1\\1\\0\end{pmatrix}\quad\text{和}\quad\begin{pmatrix}-2\\0\\1\end{pmatrix}$$

的所有线性组合所构成的集合。换句话说，解集是

$$
\operatorname{Span}\left\{
\begin{pmatrix}1\\1\\0\end{pmatrix},
\begin{pmatrix}-2\\0\\1\end{pmatrix}
\right\}.
$$

我们知道如何画出 $\mathbb{R}^3$ 中两个不共线向量的张成：它是一张平面。

**例（第 34 页）** （图：$Ax=0$ 的解集是 $\mathbb{R}^3$ 中过原点的一张平面。）

---

## 张成与子空间（Span and Subspace）

### 定理与证明（第 36–39 页）

**定理（张成空间是子空间，子空间也是张成空间）** 如果 $v_1,v_2,\ldots,v_p$ 是 $\mathbb{R}^n$ 中的任意向量，则 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 是 $\mathbb{R}^n$ 的一个子空间。此外，$\mathbb{R}^n$ 的任意子空间都可以写成 $\mathbb{R}^n$ 中 $p$ 个线性无关向量的集合的张成，其中 $p\le n$。

注意：如果 $V=\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$，我们说 $V$ 是由向量 $v_1,v_2,\ldots,v_p$ 张成（或生成）的子空间。我们称 $\{v_1,v_2,\ldots,v_p\}$ 是 $V$ 的一个生成集（spanning set）。

现在给出该定理的证明。证明论证的第一部分是计算；第二部分才具有启发性，并能让人洞察到前面章节所给出的几何解释。

**证明（第 37–38 页）** 要证明 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 是子空间，我们验证子空间的三条定义性质：

1. 零向量 $0=0v_1+0v_2+\cdots+0v_p$ 在张成中。
2. 如果 $u=a_1v_1+a_2v_2+\cdots+a_pv_p$ 和 $v=b_1v_1+b_2v_2+\cdots+b_pv_p$ 都在 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 中，那么

$$
u+v=(a_1+b_1)v_1+(a_2+b_2)v_2+\cdots+(a_p+b_p)v_p
$$

也在 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 中。

3. 如果 $v=a_1v_1+a_2v_2+\cdots+a_pv_p$ 在 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 中，且 $c$ 是标量，那么

$$
cv=ca_1v_1+ca_2v_2+\cdots+ca_pv_p
$$

也在 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 中。

由于 $\operatorname{Span}\{v_1,v_2,\ldots,v_p\}$ 满足子空间的三条定义性质，所以它是子空间。

**证明（续，第 39 页）** 现在设 $V$ 是 $\mathbb{R}^n$ 的一个子空间。如果 $V$ 是零子空间，那么它是空集的张成，因此可以假设 $V$ 非零。在 $V$ 中选取一个非零向量 $v_1$。如果 $V=\operatorname{Span}\{v_1\}$，则已证完。否则，存在一个向量 $v_2$，它属于 $V$ 但不属于 $\operatorname{Span}\{v_1\}$。于是 $\operatorname{Span}\{v_1,v_2\}$ 包含于 $V$；并且根据张成递增判别法，集合 $\{v_1,v_2\}$ 线性无关。如果 $V=\operatorname{Span}\{v_1,v_2\}$，则已证完。否则，继续这样做，直到把 $V$ 写成

$$V=\operatorname{Span}\{v_1,v_2,\ldots,v_p\},$$

其中 $\{v_1,v_2,\ldots,v_p\}$ 是某个线性无关集合。根据宽矩阵观察，这一过程至多经过 $n$ 步就会终止。$\square$

### 宽矩阵观察（第 40 页）

对于证明论证的第二部分，我们先处理宽矩阵观察。

回顾：$Ax=0$ 有非平凡解，当且仅当 $A$ 有一列没有主元。

假设 $A$ 的列数多于行数。那么 $A$ 不可能每一列都有主元（每行至多有一个主元），因此它的列自动线性相关。

**观察：** 宽矩阵（列数多于行数的矩阵）的列线性相关。

### 张成递增判别法（第 41–43 页）

接下来处理张成递增判别法。它与向量集合的线性无关概念有关。以下是一些关于线性无关的事实：

1. 两个向量线性相关，当且仅当它们共线，即其中一个是另一个的标量倍。
2. 任何包含零向量的集合都线性相关。
3. 如果 $\{v_1,v_2,\ldots,v_k\}$ 的某个子集线性相关，那么 $\{v_1,v_2,\ldots,v_k\}$ 也线性相关。

（原讲义第 42 页重复了上述三条事实。）

下面的定理精确地表述了张成递增判别法。

**定理（张成递增判别法）** 向量集合 $\{v_1,v_2,\ldots,v_k\}$ 线性无关，当且仅当对每个 $j$，向量 $v_j$ 都不在 $\operatorname{Span}\{v_1,v_2,\ldots,v_{j-1}\}$ 中。

**观察：** 如果你通过一次加入一个向量来构造向量集合，并且每次加入向量时张成都会变大，那么你的集合线性无关。

接下来几页用图形说明这一观察。

### 张成递增判别法的图示（第 44–46 页）

- 只包含一个向量 $\{v\}$ 的集合在 $v\neq 0$ 时线性无关，因为 $xv=0$ 蕴含 $x=0$。
- 当我们加入与 $v$ 不共线的 $w$ 时，张成变大了。
- 我们加入与 $\{v,w\}$ 不共面的 $u$，因此张成变大了。

### 子空间包含其向量的张成（第 47 页）

回顾向量子空间 $V$ 的定义：

1. 如果 $v$ 是 $V$ 中的向量，那么由第三条性质，$v$ 的所有标量倍都在 $V$ 中。换句话说，经过 $V$ 中任意非零向量的直线也包含在 $V$ 中。
2. 如果 $u,v$ 是 $V$ 中的向量，$c,d$ 是标量，那么由第三条性质，$cu,dv$ 也在 $V$ 中；再由第二条性质，$cu+dv$ 在 $V$ 中。因此，整个 $\operatorname{Span}\{u,v\}$ 都包含在 $V$ 中。
3. 类似地，如果 $v_1,v_2,\ldots,v_n$ 都在 $V$ 中，那么 $\operatorname{Span}\{v_1,v_2,\ldots,v_n\}$ 包含在 $V$ 中。换句话说，子空间包含其中任意向量的张成。

**观察：** 如果你选取足够多的向量，那么最终它们的张成会填满 $V$；因此我们已经可以看到，一个子空间就是一个张成空间。

### 总结与下一讲（第 48 页）

**总结**

- 向量空间
- 线性无关
- 张成与子空间

**下一讲**

我们将学习向量空间的基与维数（Basis and Dimension）。

---

*译注：本译文按原讲义逐页翻译；原文中的示意图未重绘，相关图形内容已用文字说明。*
