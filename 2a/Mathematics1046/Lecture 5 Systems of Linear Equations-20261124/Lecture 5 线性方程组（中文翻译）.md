# 第 5 讲：线性方程组

**COMP1046 —— 计算机科学家数学**

Dr. Ferrante Neri / Dr. Tony Bellotti / Dr. Alan Chong

> 中文翻译，原文见 [Lecture 5.pdf](Lecture%205.pdf)。下文中的“幻灯片 N”对应原幻灯片右下角的页码；标题页和章节过渡页没有页码。

---

## 幻灯片 1 · 学习目标

到本讲结束时，我们将学习：

- 线性方程组的定义
- 直接法
- 高斯消元法
- 小结

**学习资源**

- 第 3 章，3.1–3.3 节：F. Neri, *Linear Algebra for Computational Sciences and Engineering*.
- D. Margalit, J. Rabinoff, B. Williams, U. Buchholtz, *Interactive Linear Algebra: UoN Edition*, <https://ulrikbuchholtz.dk/ila>
- Carl D. Meyer, *Matrix Analysis and Linear Algebra*.

---

## 章节页 · 线性方程组

## 幻灯片 3 · 历史

以下内容取自 Meyer 的教材：

> **例**
>
> 三捆上等谷物、两捆中等谷物和一捆下等谷物，共卖 39 斗。两捆上等谷物、三捆中等谷物和一捆下等谷物，共卖 34 斗；一捆上等谷物、两捆中等谷物和三捆下等谷物，共卖 26 斗。问每捆上等谷物、每捆中等谷物和每捆下等谷物各卖多少？（出自中国古代典籍《九章算术》，即 “Chiu-chang Suan-shu”）

## 幻灯片 4 · 历史

以下内容取自 Meyer 的教材：

> **例**
>
> 中国古代数学家“看透”了这个问题/事物的“核心”（或者说“真相”）。他们发展出一套带有特定计算规则的方法体系，这套方法先传到日本，后来又传到欧洲。今天，上面的文字描述可以表示成如下形式：
>
> $$
> \begin{cases}
> x+2y+3z=6\\
> 2x-3y+2z=14\\
> 3x+y-z=-2.
> \end{cases}
> $$
>
> 这不过是一个线性方程组（注意：像 Meyer 的教材那样，有些书不写大括号，但标准 LaTeX 默认会排版出大括号）。

> 译注：原文这一页给出的方程组与上一页《九章算术》的谷物价钱问题并不对应；此处按原文照译。

## 幻灯片 5 · 线性方程

**定义**

关于未知数 $x,y,z,\ldots$ 的方程称为**线性方程**，如果方程两边都是 $x,y,z,\ldots$ 的（常数）倍数之和，再加上一个可选的常数。

**例**

下列方程是线性方程：

$$
\begin{aligned}
3x-4y&=28,\\
-x-z&=100.
\end{aligned}
$$

但下面这些不是：

$$
\begin{aligned}
3x+yz&=3,\\
\sin x-\cos y&=2.
\end{aligned}
$$

## 幻灯片 6 · 线性方程组

**定义**

线性方程组是若干线性方程的集合。含有 $n$ 个未知数的 $m$ 个线性方程组成的方程组写作

$$
\begin{cases}
a_{11}x_1+a_{12}x_2+\cdots+a_{1n}x_n=b_1\\
a_{21}x_1+a_{22}x_2+\cdots+a_{2n}x_n=b_2\\
\quad\vdots\\
a_{m1}x_1+a_{m2}x_2+\cdots+a_{mn}x_n=b_m,
\end{cases}
$$

其中 $x_j$ 是未知数，$a_{ij}$ 和 $b_i$ 是已知常数。$a_{ij}$ 是方程组的**系数**，$b_i$ 是方程组的**右端项**。

## 幻灯片 7 · 线性方程组

回顾：线性方程组可以简洁地写成矩阵方程 $Ax=b$：

$$
\underbrace{\begin{pmatrix}
a_{11}&a_{12}&\cdots&a_{1n}\\
a_{21}&a_{22}&\cdots&a_{2n}\\
\vdots&\vdots&\ddots&\vdots\\
a_{m1}&a_{m2}&\cdots&a_{mn}
\end{pmatrix}}_{A}
\underbrace{\begin{pmatrix}
x_1\\x_2\\\vdots\\x_n
\end{pmatrix}}_{x}
=
\underbrace{\begin{pmatrix}
b_1\\b_2\\\vdots\\b_m
\end{pmatrix}}_{b},
$$

其中 $m\times n$ 矩阵 $A$ 的各列为 $v_1,\ldots,v_n$：

$$
A=\begin{pmatrix}
|&|&&|\\
v_1&v_2&\cdots&v_n\\
|&|&&|
\end{pmatrix},\qquad
x=\begin{pmatrix}x_1\\x_2\\\vdots\\x_n\end{pmatrix},\qquad
b=\begin{pmatrix}b_1\\b_2\\\vdots\\b_m\end{pmatrix}.
$$

注意 $v_1,\ldots,v_n$ 和 $b$ 都是 $\mathbb R^m$ 中的向量，而 $x$ 是 $\mathbb R^n$ 中的向量。

## 幻灯片 8 · 线性方程组

还要回顾：矩阵 $A$ 与 $\mathbb R^n$ 中的向量 $x$ 的乘积 $Ax$ 为

$$
\begin{pmatrix}
|&|&&|\\
v_1&v_2&\cdots&v_n\\
|&|&&|
\end{pmatrix}
\begin{pmatrix}
x_1\\x_2\\\vdots\\x_n
\end{pmatrix}
=x_1v_1+x_2v_2+\cdots+x_nv_n.
$$

由此得到向量方程

$$
x_1v_1+x_2v_2+\cdots+x_nv_n=b.
$$

## 幻灯片 9 · 线性方程组

**例**

考虑如下线性方程组：

$$
\begin{cases}
x_1+x_2=1\\
x_2+x_3=2\\
x_3+x_1=3,
\end{cases}
$$

它可以写成向量方程。首先，按照定义改写该方程组：

$$
\begin{cases}
1x_1+1x_2+0x_3=1\\
0x_1+1x_2+1x_3=2\\
1x_1+0x_2+1x_3=3.
\end{cases}
$$

## 幻灯片 10 · 线性方程组

**例**

这可以表示成矩阵方程

$$
\begin{pmatrix}
1&1&0\\
0&1&1\\
1&0&1
\end{pmatrix}
\begin{pmatrix}
x_1\\x_2\\x_3
\end{pmatrix}
=
\begin{pmatrix}
1\\2\\3
\end{pmatrix}.
$$

最后，表示成向量方程

$$
x_1\begin{pmatrix}1\\0\\1\end{pmatrix}
+x_2\begin{pmatrix}1\\1\\0\end{pmatrix}
+x_3\begin{pmatrix}0\\1\\1\end{pmatrix}
=\begin{pmatrix}1\\2\\3\end{pmatrix}.
$$

## 幻灯片 11 · 解集

**定义（解集）**

- 方程组的**解**是使所有方程同时成立的一组数 $x,y,z,\ldots$。
- 方程组的**解集**是所有解的集合。
- **求解**方程组，就是用含有若干参数的公式求出所有解。

## 幻灯片 12 · 三种可能性

对任何线性方程组，其解集只有三种可能：

- **无解**：解集为空集。
- **唯一解**：有且仅有一组 $x_i$ 的值同时满足所有方程。
- **无穷多解**：有无穷多个解。

## 幻灯片 13 · 解集

**例**

考虑如下线性方程组。它可以表示成矩阵方程：

$$
\begin{cases}
4x_1+5x_2+6x_3=32\\
7x_1+8x_2+9x_3=50.
\end{cases}
$$

很容易验证 $x=\begin{pmatrix}1\\2\\3\end{pmatrix}$ 是它的解：

$$
\begin{pmatrix}
4&5&6\\
7&8&9
\end{pmatrix}
\begin{pmatrix}
1\\2\\3
\end{pmatrix}
=1\begin{pmatrix}4\\7\end{pmatrix}
+2\begin{pmatrix}5\\8\end{pmatrix}
+3\begin{pmatrix}6\\9\end{pmatrix}
=\begin{pmatrix}32\\50\end{pmatrix}.
$$

## 幻灯片 14 · 求解线性方程组

- 在前一个例子中，验证 $x_i$ 是某个线性方程组的解，是很容易的。
- 因此，面对这样一个方程组时，主要任务就是**求解它**。
- 这意味着：要判断方程组是否有解；如果有解，还要判断解集是只有一个唯一解，还是有无穷多解。
- 一个主要工具是**高斯消元法**（或称**行化简**）算法。
- 在此之前，我们先从几何角度理解 $Ax=b$ 在代数上有解（即**相容**）意味着什么。

## 幻灯片 15 · 张成与相容性

设 $A=\begin{pmatrix}|&|&&|\\ v_1&v_2&\cdots&v_n\\ |&|&&|\end{pmatrix}$ 是以 $v_1,v_2,\ldots,v_n$ 为列的矩阵。那么

$$
\begin{aligned}
Ax=b\text{ 有解}
&\iff \text{存在 }x_1,x_2,\ldots,x_n\text{，使得 }
A\begin{pmatrix}x_1\\x_2\\\vdots\\x_n\end{pmatrix}=b\\
&\iff \text{存在 }x_1,x_2,\ldots,x_n\text{，使得 }
x_1v_1+x_2v_2+\cdots+x_nv_n=b\\
&\iff b\text{ 是 }v_1,v_2,\ldots,v_n\text{ 的线性组合}\\
&\iff b\text{ 位于 }A\text{ 的列向量张成的空间中。}
\end{aligned}
$$

（几何直观）

## 幻灯片 16 · 张成与相容性

**例**

设

$$
A=\begin{pmatrix}
2&1\\
-1&0\\
1&-1
\end{pmatrix},
\qquad
b=\begin{pmatrix}
1\\-1\\2
\end{pmatrix}.
$$

对于由矩阵方程 $Ax=b$ 表示的线性方程组，它的解是什么？

首先注意，$A=\begin{pmatrix}|&|\\ v_1&v_2\\ |&|\end{pmatrix}$，其中

$$
v_1=\begin{pmatrix}2\\-1\\1\end{pmatrix},
\qquad
v_2=\begin{pmatrix}1\\0\\-1\end{pmatrix}.
$$

目标向量为 $b=\begin{pmatrix}1\\-1\\2\end{pmatrix}$。

## 幻灯片 17 · 张成与相容性

**例**

从几何上看，可以观察到 $b$ 属于 $\operatorname{Span}\{v_1,v_2\}$。

事实上，

$$
b=v_1-v_2
\quad\Longrightarrow\quad
x=\begin{pmatrix}1\\-1\end{pmatrix}.
$$

## 幻灯片 18 · 增广矩阵

线性方程组可以方便地写成**增广矩阵**的形式。

**例**

$$
\begin{cases}
x+2y+3z=6\\
2x-3y+2z=14\\
3x+y-z=-2
\end{cases}
\quad\longrightarrow\quad
\begin{pmatrix}
1&2&3&6\\
2&-3&2&14\\
3&1&-1&-2
\end{pmatrix}.
$$

细竖线表示等号。对于写成矩阵方程 $Ax=b$ 的线性方程组，我们使用的记号是 $[A\mid b]$。

## 幻灯片 19 · 增广矩阵

**例**

考虑如下线性方程组：

$$
\begin{cases}
2x-y+z=3\\
x+2z=3\\
x-y=1
\end{cases}
$$

将其改写为增广矩阵的形式。

## 幻灯片 20 · 增广矩阵

**例**

首先改写为

$$
\begin{cases}
2x-1y+1z=3\\
1x+0y+2z=3\\
1x-1y+0z=1.
\end{cases}
$$

于是

$$
A=\begin{pmatrix}
2&-1&1\\
1&0&2\\
1&-1&0
\end{pmatrix},
\qquad
b=\begin{pmatrix}3\\3\\1\end{pmatrix},
$$

所以

$$
[A\mid b]=
\begin{pmatrix}
2&-1&1&3\\
1&0&2&3\\
1&-1&0&1
\end{pmatrix}.
$$

## 章节页 · 求解线性方程组：涉及可逆矩阵的矩阵方程

## 幻灯片 22 · 涉及可逆矩阵的矩阵方程

- 考虑线性方程组 $Ax=b$，它写成矩阵方程，其中矩阵 $A$ 是方阵并且可逆。
- 通过直接计算：

$$
\begin{aligned}
Ax&=b\\
A^{-1}Ax&=A^{-1}b\\
x&=A^{-1}b,
\end{aligned}
$$

其中 $x$ 是唯一的，因为逆矩阵 $A^{-1}$ 是唯一的。

## 幻灯片 23 · 练习

用直接计算求解下列线性方程组。可以假设该矩阵是可逆的。

$$
\begin{pmatrix}
1&1&0\\
0&1&1\\
1&0&1
\end{pmatrix}
\begin{pmatrix}
x_1\\x_2\\x_3
\end{pmatrix}
=
\begin{pmatrix}
1\\2\\3
\end{pmatrix}.
$$

## 幻灯片 24 · 练习答案

首先，直接计算（例如，先使用拉普拉斯展开）：

$$
A^{-1}=
\begin{pmatrix}
1/2&-1/2&1/2\\
1/2&1/2&-1/2\\
-1/2&1/2&1/2
\end{pmatrix}.
$$

然后，

$$
x=A^{-1}b=
\begin{pmatrix}
1/2&-1/2&1/2\\
1/2&1/2&-1/2\\
-1/2&1/2&1/2
\end{pmatrix}
\begin{pmatrix}
1\\2\\3
\end{pmatrix}
=
\begin{pmatrix}
1\\0\\2
\end{pmatrix}.
$$

把 $x$ 代入方程组的向量方程形式，即可直接验证：

$$
1\begin{pmatrix}1\\0\\1\end{pmatrix}
+0\begin{pmatrix}1\\1\\0\end{pmatrix}
+2\begin{pmatrix}0\\1\\1\end{pmatrix}
=
\begin{pmatrix}1\\2\\3\end{pmatrix}.
$$

## 幻灯片 25 · 几点说明

- 这里的主要问题在于直接计算 $A^{-1}$。这在理论分析中很有用，可用于化简某些公式，但不适用于实际应用。
- 这也仅限于可逆方阵 $A$。
- 需要一种更通用、计算成本更低的方法。教材采用的方法是高斯消元法。

## 章节页 · 线性方程组的相容性

## 幻灯片 27 · 相容性

**定义**

含有 $n$ 个未知数的 $m$ 个线性方程组成的方程组，如果至少有一个解，则称它是**相容的**；如果无解，则称它是**不相容的**。

如果已经知道解集是什么，那么判断一个线性方程组是否相容就很直接了。

## 幻灯片 28 · 相容性的条件

那么，关键就在于找出线性方程组相容的条件。

**定义**

设 $Ax=b$ 是某个线性方程组的矩阵方程。以下命题相互等价，都表示 $[A\mid b]$ 是相容的：

- $\operatorname{rank}[A\mid b]=\operatorname{rank}(A)$。
- 对 $[A\mid b]$ 进行行化简时，永远不会出现如下形式的行：

$$
\begin{pmatrix}
0&0&\cdots&0&\alpha
\end{pmatrix},
\qquad \alpha\neq 0.
$$

## 幻灯片 29 · 相容性的条件

**例**

下面的线性方程组是否相容？

$$
\begin{cases}
x+2y+3z=6\\
2x-3y+2z=14\\
3x+y-z=-2.
\end{cases}
$$

接下来注意到，下面的操作不仅能对 $[A\mid b]$ 进行行化简，并以特定条件刻画它是否相容，而且还能求出解。我们首先构造增广矩阵：

$$
\begin{cases}
x+2y+3z=6\\
2x-3y+2z=14\\
3x+y-z=-2
\end{cases}
\quad\longrightarrow\quad
\begin{pmatrix}
1&2&3&6\\
2&-3&2&14\\
3&1&-1&-2
\end{pmatrix}.
$$

## 幻灯片 30 · 相容性的条件

**例**

首先，通过减去第一行的适当倍数，在第一列产生零（即消去 $x$）：

$$
\begin{pmatrix}
1&2&3&6\\
2&-3&2&14\\
3&1&-1&-2
\end{pmatrix}
\xrightarrow{R_2=R_2-2R_1}
\begin{pmatrix}
1&2&3&6\\
0&-7&-4&2\\
3&1&-1&-2
\end{pmatrix}
\xrightarrow{R_3=R_3-3R_1}
\begin{pmatrix}
1&2&3&6\\
0&-7&-4&2\\
0&-5&-10&-20
\end{pmatrix}.
$$

## 幻灯片 31 · 相容性的条件

**例**

接下来，将第三行除以 $-5$（这样可以避免在改为将第二行除以 $-7$ 时产生分数）。

$$
\begin{pmatrix}
1&2&3&6\\
0&-7&-4&2\\
0&-5&-10&-20
\end{pmatrix}
\xrightarrow{R_3=R_3\div(-5)}
\begin{pmatrix}
1&2&3&6\\
0&-7&-4&2\\
0&1&2&4
\end{pmatrix}
\xrightarrow{R_2\leftrightarrow R_3}
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&-7&-4&2
\end{pmatrix}.
$$

注意，之后我们交换了第二行和第三行。

## 幻灯片 32 · 相容性的条件

**例**

接下来进行以下两步操作：

$$
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&-7&-4&2
\end{pmatrix}
\xrightarrow{R_3=R_3+7R_2}
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&0&10&30
\end{pmatrix}
\xrightarrow{R_3=R_3\div 10}
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&0&1&3
\end{pmatrix}.
$$

## 幻灯片 33 · 相容性的条件

**例**

现在把这个增广矩阵改写回方程组：

$$
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&0&1&3
\end{pmatrix}
\quad\longrightarrow\quad
\begin{cases}
x+2y+3z=6\\
y+2z=4\\
z=3.
\end{cases}
$$

由 $z=3$，再回代得到

$$
(x,y,z)=(1,-2,3).
$$

## 章节页 · 高斯消元法

## 幻灯片 35 · 计算复杂度

- 用拉普拉斯展开计算行列式，再通过求逆方阵来直接计算，计算代价很高。其计算复杂度为 $O(n!)$。
- 高斯消元法的复杂度为 $O(n^3)$。
- 还有其他方法结合了这两类思路，例如 LU 分解（Meyer）。对某些矩阵，可以分解 $A=LU$，其中 $L$ 是下三角矩阵，$U$ 是上三角矩阵。$L$ 和 $U$ 由高斯消元法得到。在 $A=LU$ 之后，求解 $Ax=b$ 的计算复杂度为 $O(n^2)$。其主要优点在于，形式为 $Ax=b'$ 的类似方程组可以复用同一个 $LU$ 分解来求解。

## 幻灯片 36 · 行阶梯形矩阵

**例**

$$
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&0&10&30
\end{pmatrix}
\quad\longrightarrow\quad
\begin{cases}
x+2y+3z=6\\
y+2z=4\\
10z=30.
\end{cases}
$$

行阶梯形矩阵可以通过回代求解。$z=3\Rightarrow y=-2,\ x=1$。进一步，如果矩阵处于**简化行阶梯形**，就认为它已经求解完毕。

$$
\begin{pmatrix}
1&0&0&1\\
0&1&0&-2\\
0&0&1&3
\end{pmatrix}
\quad\longrightarrow\quad
\begin{cases}
x=1\\
y=-2\\
z=3.
\end{cases}
$$

## 幻灯片 37 · 行化简

- **行化简**是把一个可解矩阵变换成适合回代的行阶梯形的算法。
- 注意，在 *Interactive Linear Algebra* 中，“高斯消元法”这一术语及其描述，指的是其他主要教材（例如 Meyer）中的**高斯-约当法**。
- 高斯-约当法是高斯消元法的一种变体。它的主要特点是产生原矩阵的简化行阶梯形，从而减少回代的需要。
- 注意：我们遵循 *Interactive Linear Algebra* 的叫法，把高斯-约当法称为“高斯消元法”（具体来说是“行化简”）。

## 幻灯片 38 · 行化简算法

- **步骤 1a**：如有必要，将第 1 行与下方某一行交换，使最左边的非零元位于第 1 行。
- **步骤 1b**：缩放第 1 行，使其第一个非零元等于 1。
- **步骤 1c**：使用行替换，使这个 1 下方的所有元都为 0。
- **步骤 2a**：将第 2 行与下方某一行交换，使最左边的非零元位于第 2 行。
- **步骤 2b**：缩放第 2 行，使其第一个非零元等于 1。
- **步骤 2c**：使用行替换，使这个 1 下方的所有元都为 0。
- **步骤 3a**：将第 3 行与下方某一行交换，使最左边的非零元位于第 3 行。依此类推。
- **最后一步**：使用行替换清除主元上方的所有元，从最后一个主元开始。

## 幻灯片 39 · 行化简

注意，在每一个主要步骤中（例如从 1a 到 1c）：

1. 主元被强制变为 1。
2. 主元上方和下方的所有项都被消去，即它们的值变为 0。

**例**

$$
\begin{pmatrix}
1&2&3&6\\
2&-3&2&14\\
3&1&-1&-2
\end{pmatrix}
\xrightarrow{\text{高斯消元法}}
\begin{pmatrix}
1&2&3&6\\
0&1&2&4\\
0&0&1&3
\end{pmatrix},
$$

$$
\begin{pmatrix}
1&2&3&6\\
2&-3&2&14\\
3&1&-1&-2
\end{pmatrix}
\xrightarrow{\text{高斯-约当法}}
\begin{pmatrix}
1&0&0&1\\
0&1&0&-2\\
0&0&1&3
\end{pmatrix}.
$$

## 幻灯片 40 · 高斯消元法

**例**

求解下列线性方程组：

$$
\begin{cases}
x_1-x_2-x_3+x_4=0\\
2x_1+2x_3=8\\
-x_2-2x_3=-8\\
3x_1-3x_2-2x_3+4x_4=7.
\end{cases}
$$

首先，把方程组表示为增广矩阵：

$$
\begin{pmatrix}
1&-1&-1&1&0\\
2&0&2&0&8\\
0&-1&-2&0&-8\\
3&-3&-2&4&7
\end{pmatrix}.
$$

## 幻灯片 41 · 高斯消元法

**例**

$$
\begin{pmatrix}
1&-1&-1&1&0\\
2&0&2&0&8\\
0&-1&-2&0&-8\\
3&-3&-2&4&7
\end{pmatrix}
\xrightarrow{R_2=R_2-2R_1}
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&-1&-2&0&-8\\
3&-3&-2&4&7
\end{pmatrix}
\xrightarrow{R_4=R_4-3R_1}
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&-1&-2&0&-8\\
0&0&1&1&7
\end{pmatrix}.
$$

## 幻灯片 42 · 高斯消元法

**例**

$$
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&-1&-2&0&-8\\
0&0&1&1&7
\end{pmatrix}
\xrightarrow{R_3=R_3-2R_2/2}
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&0&0&-1&-4\\
0&0&1&1&7
\end{pmatrix}
\xrightarrow{R_3=R_3-R_1/2}
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&0&0&-1&-4\\
0&0&1&1&7
\end{pmatrix}.
$$

> 译注：原幻灯片这两处行变换标注疑有笔误。按矩阵结果，第一步实际对应 $R_3\leftarrow R_3+\frac12R_2$；第二步没有改变矩阵。

## 幻灯片 43 · 高斯消元法

**例**

要得到行阶梯形，最后一步是什么？

$$
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&0&0&-1&-4\\
0&0&1&1&7
\end{pmatrix}
\xrightarrow{R_3\leftrightarrow R_4}
\begin{pmatrix}
1&-1&-1&1&0\\
0&2&4&-2&8\\
0&0&1&1&7\\
0&0&0&-1&-4
\end{pmatrix}.
$$

## 幻灯片 44 · 高斯消元法

**例**

从第 4 行到第 1 行进行回代：

- 最后一行 $\begin{pmatrix}0&0&0&-1\mid -4\end{pmatrix}$ 表示线性方程 $-x_4=-4$，因此 $x_4=4$。
- 第三行 $\begin{pmatrix}0&0&1&1\mid 7\end{pmatrix}$ 表示 $x_3+x_4=7$。代入 $x_4=4$，得到 $x_3=3$。
- 第二行 $\begin{pmatrix}0&2&4&-2\mid 8\end{pmatrix}$ 表示 $2x_2+4x_3-2x_4=8$。代入 $x_3=3,\ x_4=4$，得到 $x_2=2$。
- 第一行 $\begin{pmatrix}1&-1&-1&1\mid 0\end{pmatrix}$ 表示 $x_1-x_2-x_3+x_4=0$。代入 $x_2=2,\ x_3=3,\ x_4=4$，得到 $x_1=1$。

因此，$x_1=1,\ x_2=2,\ x_3=3,\ x_4=4$。

## 章节页 · 小结

## 幻灯片 46 · 迭代法

- 行化简（高斯消元法和高斯-约当法）是一种**精确方法**，它把线性方程组的增广矩阵表示变换成一种（几乎）已经解出的形式。
- 还有其他**迭代方法**：它们对初始猜测 $x^{(0)}$ 反复应用某些公式，以求出方程组的解。
- 精确方法会在有限时间内收敛到理论解 $x^*$；与之不同，迭代法本质上是近似的。换句话说，它们在一定条件下收敛（例如，当 $k\to\infty$ 时，$\lvert x^*-x^{(k)}\rvert\to 0$）。

## 幻灯片 47 · 迭代法

- 例子包括雅可比法，它基于雅可比对角化算法。
- 该方法适用于实对称矩阵 $A$（回顾其性质 $A=A^T$）。
- 本讲不详细展开，参见 Meyer 的主要教材。从概念上（几何上）说，该算法通过平面旋转来消去（即令其为零）最大的非对角元。
- 该算法可以用来消去主元下方的那些元，作为生成行阶梯形的另一种手段。一般方法论称为**正交约化**。

## 幻灯片 48 · 小结与下一讲

**小结**

- 线性方程组的定义
- 直接法
- 高斯消元法
- 小结

**下一讲**

我们将学习向量空间。
