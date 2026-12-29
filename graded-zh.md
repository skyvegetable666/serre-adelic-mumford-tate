# Serre 的阿代尔 Mumford–Tate 猜想能归约到哪些比较

[英文证明，共九页](graded.pdf) · [公式与出处](sources.md) · [有限算例](check_graded.py)

**结论有条件。** 最后要控制的是所有素数的联合像。对数域上的一个特化点，只需比较共轭表示的一张迹表，再检验有限个分次周期配对在每个素数上的消失。下面区分这个归约的证明与所引用的比较定理。数域上的开像结论在 [OpenAI 定理 J](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/Spec.lean#L79-L104) 中已有更强的表述。

## 1. 原命题与范围

设特征零有限生成域 $k$ 已指定复嵌入， $V$ 为有限个光滑射影簇的有理 Betti 上同调之直和， $M$ 为其 Mumford–Tate 群。把极大环面的几何余特征格除以余根格，得到代数基本群 $\Pi$。保留其中的挠元。设 $\mu$ 为 Hodge 余特征，令

$$
 B=\sum_\sigma\mathbb Z\,\sigma[\mu],\qquad A=\Pi/B.
$$

这里 $\sigma$ 遍历有理数域的绝对 Galois 群。若 $A=0$，称 Hodge 结构为 Hodge 极大的。[Serre 猜想](https://arxiv.org/pdf/1508.06426#page=5) 预言在这一条件和各素数代数单值群连通的条件下，联合 Galois 像在 $M(\mathbb A_f)$ 中开。

更一般地，令 $f:M^\sharp\to M$ 为对应于 $B$ 的连通中心同源映射。英文定理 1 在下述输入下证明，经过一次有限扩域，联合像在这个覆盖的整点像中开。在充分大的素数上还有

$$
 \Gamma'_p=f(M^\sharp(\mathbb Z_p)),\qquad
 M(\mathbb Z_p)/\Gamma'_p\simeq A/(p\theta_p-1)A .
$$

其中 $\theta_p$ 是算术 Frobenius。[覆盖稿引理 6](main.pdf) 用连通核把结论传给相容张量子商。通过射影修改、拉回和迹映射，以及射影直线的二次上同调，一并得到光滑固有情形与 Tate 扭曲。

## 2. 为什么只取一个数域点

先假设在指定嵌入下，某个素数 $r$ 的连通代数单值群等于 $M_{\mathbb Q_r}$。选有限个共同逐点稳定子为 $M$ 的有理 Hodge 张量。有限扩域消去 $r$ 处的分支群之后，几何回路在 $r$ 处固定这些张量。回路矩阵是有理的，故也在 Betti 空间中固定。由固定部分定理，它们沿整个族仍为 Hodge 张量，余特征的 $M$ 共轭类不变。

用 Hilbert 不可约性选一个保持整个 $r$ 进像的闭点。扩张剩余数域到 $E$，使张量的代数 de Rham 坐标有定义、各代数单值群连通、各素数像相互独立。坐标的代数性是额外输入。记这个点的像为 $C=\prod_p C_p$，局部代数闭包为 $L_p$。有 $L_r=M_{\mathbb Q_r}$。

## 3. 每个配对可以分别检验

由 Poincaré 对偶和 Künneth，把每个定义张量分成若干 $H^{2d}(X)(d)$ 中的分量 $h$。略去可直接处理的零次上同调。记对应的 de Rham 类为 $w$，并令 $[w]$ 表示它在零次分次中的像。在 $Y=X\times\mathbb P^d$ 上加上第二因子的超平面类的 $d$ 次幂。新类的 Betti 坐标为 $(h,1)$。对原张量空间对偶的一组有理基逐个取

$$
 \gamma_a(u,z)=a(u)-a(h)z .
$$

每一行的复周期配对为零。第二个坐标固定了比例。对固定的数域嵌入 $\tau:E\to\overline{\mathbb Q}\sb{p}$，让 $\iota$ 遍历其到代数闭包的延拓，记 $j\sb{\iota}$ 为 Hodge–Tate 分次比较。所需的局部输入是

$$
 \gamma_a(j_\iota([w]),1)=0
$$

对每一行各自在一组正 Haar 测度的延拓上成立。每个素数至少检验一个 $\tau$，充分大的素数检验全部 $\tau$。在 Hodge 极大情形，大素数处只需选取能够连同 Frobenius 作用一起整生成 $\Pi$ 的非空一组嵌入。

**为何正测度足够。** 写 $\iota=\iota_0\sigma$，其中 $\sigma\in G_E$。改变延拓会把比较向量变为 $\rho_p(\sigma)^{-1}j_{\iota_0}([w])$。每行条件因此是群矩阵及其逆矩阵元的多项式方程。若紧群的 Zariski 闭包连通，任何这样的方程在正测度集合上成立，就在整个群上成立。

证明时，在零集中选与紧群有正测度交集且维数最小的不可约闭子集 $Z$。两个不同的左平移只在更低维处相交，平移回 $Z$ 可知交集测度为零。每个平移的测度相同且为正，故只有有限多个不同平移。稳定子的指数有限，因连通性而 Zariski 稠密。它平移 $Z$ 中一个群元素就得到稠密集，故 $Z$ 是整个代数群。

逐行应用可知对每个延拓都有 $j_\iota([w])=h$。改变延拓立刻给出 $C_p$ 固定 $h$。此外取一个把全部 Betti 张量送到其 de Rham 值的代数同构，用分裂 Hodge 滤过的余特征把它转成到分次空间的同构，再复合 Hodge–Tate 比较。所得自同构固定所有定义张量，因而属于 $M(\mathbb C_p)$。这给出所需的群内共轭，连同 $\Pi$ 中的挠元信息一起保留。

连通性确实有用。例如二元群交换两个坐标， $(1,0)$ 的轨道里每个坐标分别有一半概率等于 $1$，却从未同时等于 $1$。即使群连通，每一级有限约化都有解也不能推出正测度。方程 $x=1$ 在 $p$ 进单位群模 $p^a$ 时总有一个解，比例却趋于零。

## 4. 一张迹表如何恢复整个群

写 $R(g)$ 为 $g$ 对 $\mathrm{End}(V)$ 的共轭作用。设 $D$ 是 $M$ 的这些作用矩阵所张成空间的维数。只需以下迹表在每个 $\mathbb Q_p$ 上、在充分大的 $\mathbb F_p$ 上都有秩 $D$。

$$
 T_p(g,h)=\mathrm{tr}\big(R(\rho_p(g)^{-1}\rho_p(h))\big),
 \qquad g,h\in G_E .
$$

上一步已经给出 $L_p\subseteq M_{\mathbb Q_p}$。迹秩不超过矩阵张成空间的维数，故两群共轭矩阵的线性张成空间相同。令两者的李代数分别为 $\mathfrak l$ 和 $\mathfrak m$。于是 $\mathfrak l$ 对 $M$ 稳定。连通的 $L_p$ 在 $\mathfrak m/\mathfrak l$ 上作用的微分为零，所以作用平凡。每个共轭矩阵都固定恒等算子，把一个共轭矩阵写成其他共轭矩阵的线性组合时，系数和必为一。故 $M$ 在这个商上也作用平凡。再微分得到

$$
 [\mathfrak m,\mathfrak m]\subseteq\mathfrak l .
$$

余下的环面维数由共同的 Frobenius 特征多项式确定。代数群的特征多项式像闭包的维数等于其秩，因为极大环面到多项式系数空间的映射只有有限纤维。Chebotarev 稠密性和有理系数使这个维数在各素数处相同。比较 $r$ 处可知 $L_p=M_{\mathbb Q_p}$。

这两个信息彼此补充。对角环面和 $\mathrm{GL}_2$ 的几何谱闭包相同，导出群不同。反过来， $\mathrm{SL}_2$ 和 $\mathrm{GL}_2$ 的几何共轭作用相同，群秩不同。

## 5. 如何控制无穷多个素数

由剩余迹秩等式与[伴随判据命题 7](adjoint.pdf)，充分大的素数处包含单连通导出群的整点像。由第 3 节的余特征比较和[覆盖稿命题 4](main.pdf)，再加入 $p$ 上方惯性群就得到 $K_p^\sharp=f(M^\sharp(\mathbb Z_p))$。商 $C_p/K_p^\sharp$ 的阶一致有界，且对应扩张只可能在固定有限集处分歧。Hermite–Minkowski 有限性和各素数独立性迫使几乎所有商平凡。

将常数域扩到 $E$ 后，泛点像由 $C$ 和几何基本群像共同生成。在充分大素数的乘积中除去各 $K_p^\sharp$，剩下的商是指数有界的阿贝尔群。几何基本群拓扑有限生成，像也就有限。其余有限多个素数处用局部开性取小开子群。这样只需一次有限扩域即可同时处理所有素数。这一步不依赖 Cadoret–Kret 猜想。

## 6. 哪些输入仍需核验

1. [SAC 素数幂转移定理 1](transfer.pdf) 给出第 4 节所用秩等式，需其第 2 节列出的 SAC I、II 输入。
2. 二处比较和数域点上 de Rham 坐标的代数性分别使用 OpenAI 的 [Zilber–Pink 定理 15.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L11461-L11475) 和 [第 15.4 节末](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L11817-L11819)。指定复嵌入处还用到 [Henriksson 命题 27](https://hexagonmath.org/pdf/2612.10554v1#page=31) 的延拓论证。
3. 第 3 节的配对零集须有正测度。令 $P$ 为从 Betti 到 de Rham 的矩阵，在去掉扭曲的基中令 $\omega$ 为加入超平面类后的列。代入 [pPeriod](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/NativeDefs.lean#L68-L71) 所需的多项式是 $\gamma_a X^{-1}\omega$。若原档案在这些几何对象上的解释成立，复端取零就给出 $p$ 进端取零。实际只需后者属于 $\mathrm{Fil}^{d+1}B_{\mathrm{dR}}$，再取第 $d$ 次分次即可。正测度引理不能自行提供这一输入。

这些比较尚未在此独立认证。有限算例只检验线性代数及量词边界，不能证明上述条件在任意簇上成立。
