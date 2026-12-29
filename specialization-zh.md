# 一个素数上的单值群何时决定全部素数的联合像

[英文证明](specialization.pdf) · [LaTeX 源码](specialization.tex) · [计算检查](check_specialization.py) · [文献与假设](sources.md)

**这是条件性证明。** 相对问题只用下文的 E1 和 E2。Serre 的绝对问题另用数域上的 J 和指定嵌入处的有理比较。本文没有独立验证 OpenAI 档案的整个形式化证明及其几何解释。

## 1. Cadoret–Kret 的问题

设 $k$ 为特征零有限生成域， $S/k$ 光滑、分离、几何连通且有限型。设 $X\to S$ 是光滑射影族。在第 $w$ 次上同调的所有素数分量上，记算术基本群的联合像为 $\Gamma$，几何基本群的像为 $\Delta$，任意概形点 $s$ 的剩余域 Galois 像为 $C\subseteq\Gamma$。用同一条路径标记各个素数的纤维。记 $L(B)$ 为局部矩阵群 $B$ 的 Zariski 闭包的单位分支。

[Cadoret–Kret 第 3.3.2.1 节](https://webusers.imj-prg.fr/~anna.cadoret/GG.pdf#page=6)预期，一个素数处的开像等价于联合开像。英文定理 1 的条件性结论是

$$
\exists r,\quad \dim L(C_r)=\dim L(\Gamma_r)
\quad\Longleftrightarrow\quad
[\Gamma:C]<\infty
\quad\Longleftrightarrow\quad
\forall\ell,\quad [\Gamma_\ell:C_\ell]<\infty.
$$

一个素数处的有限指数已经蕴含左端的维数相等。这个结论也适用于有限直和，以及从光滑射影族中去掉相对严格正规交叉除子得到的开簇族。有限指数以该族自己的算术像为参照。

## 2. 需要的数域输入

对数域上相应的联合上同调及固定有限扩域，在同一 Betti 整基下假设

- **E1**　各素数的有理 Zariski 闭包来自同一个定义在 $\mathbb Q$ 上的群。
- **E2**　当此群 $G$ 连通时，对每个固定次数 $b$，所有充分大的 $\ell$ 都满足下述结论。若矩阵及逆矩阵条目中次数不超过 $b$ 的多项式在剩余像上为零，它就消失在 $G$ 的整闭包的整个几何特殊纤维上。允许系数在 $\overline{\mathbb F}_\ell$ 中随 $\ell$ 变化。

[定理 E 的组装声明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Proofs/PeriodComparison.lean#L563-L568)和[具体量词](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/E/BaseDefs.lean#L85-L124)给出了这两个条件的候选来源。证明只需要选出的一个数域纤维及有限扩域上的结论。

## 3. 怎样从一个素数过渡到所有素数

**选取一个数域纤维。** 把 $s$ 处的系统扩展到其剩余域在常数域上的光滑模型。对紧 $r$ 进像的开正规有限生成 $\mathrm{pro}\text{-}r$ 子群取 Frattini 商，再用 Hilbert 不可约性，选到在 $r$ 处保留整个 $C_r$ 的数域纤维。先扩域消掉 $r$ 处的分支群，再用 [Gajda–Petersen 定理 1.1](https://arxiv.org/pdf/1103.2893#page=2)做一次有限扩域，使数域纤维的像为 $B=\prod_\ell B_\ell\subseteq C$。有限指数限制不改变连通代数群。由 E1 及维数相等，得到同一标记下的 $G_{\mathbb Q_r}=L(\Gamma_r)$。

**确定究竟要控制哪个子群。** 置 $G_1=G$， $G_{i+1}=[G,G_i]$。令 $P$ 为这串代数子群的稳定项。若 $G$ 约化， $P=G^{\mathrm{der}}$。一般情况下 $P$ 甚至可能是加法群。记 $K_\ell(P)=P(\mathbb Q_\ell)\cap\mathrm{GL}\sb n(\mathbb Z_\ell)$。英文命题 2 证明

$$
\sup_\ell [K_\ell(P):B_\ell\cap K_\ell(P)]<\infty .
$$

在好素数处，令 $U$ 是剩余像中幺幂元对数的线性张成。稳定性方程是二次的，由 E2 得 $U$ 为李理想。剩余像在 $\mathfrak g/U$ 上的像的阶与 $\ell$ 互素。Jordan 定理给出固定正整数 $a$，使任意两个像元素的 $a$ 次幂交换。依次固定两个变量之一并应用 E2，再利用幂映射在充分大特征下占优，可得整个伴随作用在商上交换。微分两次得到

$$
[[\mathfrak g,\mathfrak g],\mathfrak g]\subseteq U,\qquad \mathfrak p\subseteq U .
$$

把 $U$ 反复替换为所有 $(\mathrm{Ad}(g)-1)U$ 的线性张成，仍包含 $\mathfrak p$，因为 $[\mathfrak g,\mathfrak p]=\mathfrak p$。迭代足够多次以后，对应的嵌套交换子曲线已经落入 $P$，切向量恰好张成 $\mathfrak p$。选出切向量构成基的曲线并连乘，Jacobian 和 Bézout 界给出模 $\ell$ 的有界指数。将最内层替换成幺幂元任意提升的 $\ell$ 次幂，用

$$
\widetilde u^\ell\equiv 1+\ell\log u\pmod{\ell^2}
$$

得到完整的第一同余层。继续取幂和闭包，得到整个第一同余子群。各个小素数用紧李群的李代数包含导代数处理。

**排除幂零商中的无限几何像。** 在 $r$ 处把几何基本群限制到映入 $G$ 的开子群。沿 $G_i/G_{i+1}$ 逐层取像，截面的共轭作用在每一层都平凡。若像无限，紧交换 $r$ 进李群的对数给出一个非零连续同态到 $\mathbb Q_r$。截面稳定的开子群对应某个光滑几何连通的有限 étale 覆盖 $Y$。于是得到 $H^1(Y_{\bar F},\mathbb Q_r)$ 中的非零 Galois 不变量。但光滑紧化和 Gysin 序列只允许权一和权二。良约化处的几何 Frobenius 没有特征值 $1$，矛盾。逐层取有限像的核，得到映入 $P(\mathbb Q_r)$ 的开子群。拓扑环路在所有素数上是同一整矩阵，故同一开子群在每个 $\ell$ 上同时映入 $K_\ell(P)$。

**合并无穷多个素数。** 上述几何开子群的像 $\Delta'$ 拓扑有限生成。各素数处的陪集作用落在同一个有限对称群中，因而只有有限多个不同的同态。所有核的交仍开，且落在 $\prod_\ell (B_\ell\cap K_\ell(P))\subseteq C$ 中。这里已经真正取得联合直积。最后 $\Delta C$ 在 $\Gamma$ 中指数有限，因为 $k(s)$ 中 $k$ 的相对代数闭包是有限扩张。故 $C$ 在 $\Gamma$ 中开。

## 4. 如何接上之前的 Larsen 和迹秩方法

当 E1 给出的 $G$ 约化时，英文第 5 节给出 E2 的两种替代输入。

- 若所选数域纤维在最终扩域上满足 [Larsen 极大性](https://arxiv.org/pdf/1707.07366#page=4)，则大素数处的 $B_\ell$ 含有单连通导群的整点像。因为提升之间只差中心元，交换子消去这个差异。中心同源的核阶一致有界，从而得到命题 2 需要的指数界。联合系统要使用相应的联合极大性。
- 设 $V$ 是该数域纤维，取上面的 Jordan 指数 $a$，只需检验 $W=(V\otimes V^\vee)^{\otimes a}$ 的迹表 $\mathrm{tr}(\sigma_\ell(g^{-1}h))$ 是否在所有充分大的 $\ell$ 处约化后保持秩。约化群的特征零像代数半单，迹配对非退化。若秩保持，剩余像的线性张成就是特征零像代数的饱和格的约化。伴随矩阵条目中次数至多 $a$ 的方程全能写成 $W$ 上的线性方程，低次部分可由恒等矩阵的不变性补齐。故前面实际用到的 E2 都成立。

这两个推导保留了 E1。第二条说明先前的迹秩方法需要证明到哪一步，尚未证明所需的秩保持。

## 5. 联合像的精确相等

设 $\Gamma$ 有一个开子群等于其投影的直积。令 $N$ 为 $\Gamma$ 自身所有有限支撑元素的闭包，支撑指分量不为单位元的素数集合。则 $D=\Gamma/N$ 有限。对任意开子群 $C$，令 $D_C$ 为其在 $D$ 中的像。记上标 $T$ 为删去有限素数集 $T$ 后的联合投影，英文命题 7 得到

$$
[\Gamma^T:C^T]=[D:D_C]
$$

对所有包含某个 $T_0(C)$ 的有限集 $T$ 成立。因为投影的核 $N_T$ 的并在 $N$ 中稠密， $C$ 开且 $CN$ 紧，故 $CN=CN_T$ 最终成立。与 [Serre 独立域](https://arxiv.org/pdf/1006.2442#page=4)的区别在于这里允许删去有限多个素数。定理 1 中的点只要再满射到这个固定有限商，就能在有限个素数之外保留整个联合像。例外集可以随点变化。

## 6. 对 Serre 原问题的作用

英文定理 9 单独使用 [OpenAI 定理 J](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/UniqueDefs.lean#L54-L91)的数域结论。在此假设下，对给定复嵌入的有限生成域上的光滑射影上同调直和，以下两件事等价。

1. 在一个素数处，连通代数单值群等于该嵌入的 Mumford–Tate 群。
2. 联合像与 Hodge 极大覆盖下某个紧开子群的像可公度，即交集在双方中都有有限指数。

从数域版本推广到给定嵌入还需要论证。[源码中的特化声明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/Spec/Claim.lean#L95-L116)区分所有嵌入上的包含和非常一般嵌入上的等式。若另采用 [Henriksson 定理 25](https://hexagonmath.org/pdf/2612.10554v1#page=30)，也要承接其额外假设。

[指定嵌入附录](prescribed-embedding.md)给出了一个直接推导，使用定理 J 和 OpenAI 单值群论文的算术回返、滤过比较与轨道指数定理。沿用 Henriksson 引理 26、命题 27 的方法，把定义该点 Mumford–Tate 群的有限组张量合成一个向量，先证明在趋近该点的代数纤维上它仍是 Hodge 向量。再用 Cattani–Deligne–Kaplan 的代数性定理和点在代数数域上的一般性，推出这些张量在整个局部系统的万有覆盖上保持 Hodge 型。选取一个保留完整单素数像的数域纤维，即得第 1 条。附录保留了所有算术输入，没有独立核验这些定理。

Hodge 极大且原像已包含于 Mumford–Tate 群的有限 adelic 点时，第二条恰给出原域上的开性。
