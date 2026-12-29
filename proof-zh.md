# Serre 的 adelic Mumford–Tate 猜想与非极大情形

**条件性证明，独立审查尚未完成。** [英文论文](main.pdf)与[来源说明](sources.md)列出了用到的外部结论。以下推导把它们作为假设，不把预印本或内部 Lean 声明当作已经完成的独立核验。

**查重更正。** OpenAI 在 2026 年 12 月 15 日已公开的[定理 J](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/Spec.lean#L79-L104)中写出了数域上的精确 adelic 像和 Hodge 极大性判据，并给出了[整体边界类与局部同余条件](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/ImageDefs.lean#L102-L124)。初次检索漏掉了这一声明。下文数域部分是从两个假设出发的另一条推导，不主张首创。对超越次数为正的有限生成域，要区分给定复嵌入与非常一般的复嵌入，详见[来源说明](sources.md)。

## 1. 命题和假设

设 $k\subset\mathbb C$ 是特征零有限生成域。先取 $k$ 上光滑射影簇的有限多个 Betti 上同调群之直和 $V$，次数可以不同。固定整格，令 $G=\mathrm{MT}(V)$。Hodge 余特征标 $\mu$ 在 $(a,b)$ 型上作用为 $z^{-a}$。在几何极大环面 $T$ 中定义

$$
\Pi=X_\ast(T)/\langle\text{coroots}\rangle,\qquad
B=\sum_{\sigma\in\mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)}
 \mathbb Z\,\sigma[\mu],\qquad A=\Pi/B.
$$

Weyl 群在 $\Pi$ 上作用平凡。这里要保留挠子群。 $\Pi$ 到 $G^{\mathrm{ab}}$ 的余特征标格的核有限。若 $\mu$ 的共轭在这个格中连有理满秩都达不到，则 Hodge 映射会落进一个真子环面的原像，与 $G$ 的极小性矛盾。因此 $A$ 有限。令 $f:G^\sharp\to G$ 为基本群像是 $B$ 的连通中心同源。 $B=\Pi$ 就是 Hodge 极大性。

使用两个输入。

1. **局部指数界。** 对上面的联合系统及所选的数域特化，经过一个固定有限扩域，Galois 像包含在 $G$ 的整点稳定子中，局部指数对所有素数有统一上界。对应 Goel 的射影上同调预印本。证明对一般有限生成域只用到原像的共同包含性和一个辅助素数处的有理比较。
2. **带标记的周期比较。** 对数域上的联合系统，取有限组共同稳定子为 $G$ 的有理 Hodge 张量。其 Betti–de Rham 像具有代数坐标。一次有限扩域容纳这些坐标后，对每个充分大的 $\ell$ 和每个嵌入，保滤过、Galois 等变的 $B_{\mathrm{dR}}$ 比较将对应的 étale 张量送到按这个嵌入取值的同一组 de Rham 张量。

第二项比有理单值群的相等多了一层信息。[第 382 组源码](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/NativeDefs.lean#L68-L72)给出一条可供检查的路径。按所列几何解释，复周期矩阵 $P$ 在代数数域上的所有关系定义一个右 $G$ 主齐性空间。取其代数点 $Q$。若 $t$ 是有理不变张量，便有 $Pt=Qt=w$，因而 $w$ 代数。等式 $Xt=w$ 是关于矩阵及其逆矩阵条目的代数关系。若局部周期矩阵 $P_\ell$ 满足按嵌入 $\iota$ 传递的所有关系，就有 $P_\ell t=\iota(w)$。有限组张量只需要一次扩域。[逐项来源说明](sources.md)标出了矩阵方向、滤过以及嵌入的量词。

**定理。** 在上述输入下，存在一个有限扩域 $L/k$，使联合像 $\Gamma_L$ 是 $f(G^\sharp(\widehat{\mathbb Z}))$ 的开子群。对每个固定的进一步有限扩域 $L'/L$，包括 $L'=L$，对所有充分大的素数都有

$$
\Gamma_{L',\ell}=f(G^\sharp(\mathbb Z_\ell)),\qquad
G(\mathbb Z_\ell)/\Gamma_{L',\ell}\simeq A/(\ell\theta_\ell-1)A,
$$

其中 $\theta_\ell$ 是算术 Frobenius 在 $A$ 上的作用。有限个坏素数处可在覆盖群中任选像落在原整格稳定子里的紧开子群。每次固定扩域后允许例外素数集改变。

## 2. 把中心覆盖和惯性放进同一个商群

取中心扩张 $1\to Z\to H\to G\to1$，其中 $Z$ 是拟平凡环面， $H^{\mathrm{der}}=G^{\mathrm{sc}}$。可以把 $G^{\mathrm{sc}}\times Z(G)^\circ\to G$ 的有限核嵌入拟平凡环面并作推出。令 $S=H/H^{\mathrm{der}}$， $P_0=G/G^{\mathrm{der}}$。提升极大环面再除去对应的余根格，得正合列

$$
0\longrightarrow X_\ast(Z)\longrightarrow X_\ast(S)\longrightarrow\Pi\longrightarrow0.
$$

记 $O=\mathbb Z_\ell$， $D_\ell$ 为单连通覆盖整点在 $K_\ell=G(O)$ 中的像。对充分大的 $\ell$，由 Lang 定理和光滑提升， $H(O)$ 到 $G(O)$ 及 $S(O)$ 都满射。提升 $G(O)$ 中元素到 $H(O)$ 再投影即得

$$
K_\ell/D_\ell\simeq S(O)/\mathrm{im}\, Z(O).
$$

令 $S^\sharp\to S$ 的余特征标格为 $B$ 在 $X_\ast(S)$ 中的原像。把 $Z$ 通过自然的图嵌入 $H\times_S S^\sharp$ 再取商，就得到 $G^\sharp$。故 $f(G^\sharp(O))$ 包含 $D_\ell$，在右端的像是 $\mathrm{im}\,S^\sharp(O)/\mathrm{im}\,Z(O)$。

在充分大的素数处环面同源在主单位群上是同构。对未分歧环面 $T_0$，记 $Y=X_\ast(T_0)$。选定相容的素于 $\ell$ 的单位根后， $T_0(\mathbb F_\ell)$ 等同于 $Y\otimes\mathbb Q/\mathbb Z$ 上 $\ell\theta_\ell-1$ 的核。该算子在有理数和 $\mathbb Z_\ell$ 上都可逆，故由连接同态得到 $Y/(\ell\theta_\ell-1)Y$。对两个环面使用同一选择并取余核，即得所求商群公式的右端。

## 3. 为什么 Hodge 共轭能生成局部所需的整个格

先在数域 $F$ 上证明，作固定有限扩域使张量坐标在 $F$ 中，且 $\Pi$ 上的有限作用在 $F$ 上分裂。令 $b_v$ 是 $v\mid\ell$ 处 Hodge–Tate 余特征标在 $\Pi$ 中的类，约定分圆特征标的权为 $1$。关键等式是

$$
\sum_{v\mid\ell}\mathbb Z[\theta_\ell]\,b_v=B.
$$

取一个将 Betti 张量送至对应 de Rham 张量的代数同构。它存在，因为同构概形有复点，且在代数数域上有限型。由复比较，这个同构拉回的滤过属于 $\mu$ 的 $G$ 轨道。固定 $\iota:\overline{\mathbb Q}\to\overline{\mathbb Q}_\ell$ 后，在 $\tau=\iota\sigma|_F$ 处得到的是 $\iota\sigma\mu$ 的滤过类型。

由输入 2，局部比较与上述代数同构在周期域上相差一个 $G$ 元素，所以它们在每个不变张量上的作用一致。每个 $G$ 表示都能实现为忠实表示及其对偶的混合张量直和的直和项。相应不变投影在两个比较下相同，故上述滤过在整个表示范畴上给出局部 de Rham 滤过。用与张量相容的 Hodge–Tate 分次比较，得到实际的余特征标与 $\iota\sigma\mu$ 在 $G$ 内共轭。所有嵌入给出全部共轭，同一处内由未分歧 Frobenius 产生相应轨道，等式得证。只比较 $V$ 一个表示上的权重列表不足以完成这一步。

## 4. 从局部格到整惯性

对 $L_v=F_v$，将 $b_v$ 提升为 $s_v\in X_\ast(S)$，使它在 $L_v$ 上不变。这可行，因为 $X_\ast(Z)$ 是置换格，一阶 Galois 上同调为零。用 $s_v$ 及其共轭定义环面态射

$$
u_v:\mathrm{Res}_{L_v/\mathbb Q_\ell}\mathbb G_m\longrightarrow S.
$$

令 $\chi_v$ 为相应 Lubin–Tate 特征标， $\eta=u_v\chi_v$。它在惯性上取遍 $u_v(O_{L_v}^{\times})$。原表示与 $\eta$ 投影到 $P_0$ 之后的比值是余特征标为零的晶体表示。由 [Wintenberger 的提升判据](https://math.stanford.edu/~conrad/papers/locchar.pdf#page=22)，它在惯性上可经每个乘法映射提升。各提升的像都在局部环面最大紧子群内，而紧交换群的全部幂子群之交在此为平凡群，可在有限商上检验。

因此惯性上的二元组 $(\rho_\ell,\eta)$ 落在 $G\times_{P_0}S$。自然映射 $H\to G\times_{P_0}S$ 是中心同源。先提升第一坐标的余特征标，再用 $X_\ast(Z)$ 校正第二坐标，得到整个二元组的余特征标提升。再次应用提升判据并利用有限态射的赋值判据，得到整点上的提升。故在第 2 节的商群里，惯性恰给出 $u_v(O_{L_v}^{\times})$ 的像。

把所有 $u_v$ 与 $Z\to S$ 合并。由第 3 节的等式，合并映射经过 $S^\sharp$，且到 $S^\sharp$ 的余特征标格是整满射。其核为环面，再用 Lang 定理与光滑提升，得到

$$
\langle D_\ell,\rho_\ell(I_v)\ (v\mid\ell)\rangle=f(G^\sharp(O)).
$$

## 5. 一个扩域同时处理所有素数

若 $c$ 界住所有局部指数，就把单连通群整点的陪集作用映到至多 $c$ 个字母的置换群。当 $\ell>c$ 时，同余核是有限 $\ell$ 群的逆极限，作用平凡。剩下的有限域点群由 $\ell$ 幂阶幺幂元生成，也作用平凡。因此 $D_\ell$ 包含在局部 Galois 像中，进而第 4 节给出所需下界。

反向包含需要同一个扩域。局部 Galois 像模去 $f(G^\sharp(O))$ 后阶数至多为 $|A|$。在所有 $\ell$ 上方它不分歧，在其他地方只可能于原系统的固定坏素点分歧。由 Hermite–Minkowski 定理，这些有限商只切出有限多个数域。取合成域，再为有限多个遗漏的系数素数取一次有限扩域，即得所有素数处的上界。

由 [Gajda–Petersen 定理 1.1](https://arxiv.org/pdf/1103.2893#page=2)，再取一次有限扩域可使联合像等于局部像的乘积。对不同次数的直和，可选 $b,q$ 使 $d_i+b\le q\le d_i+2b$ 对所有 $i$ 成立。将各 $X_i$ 乘以 $q-d_i-b$ 个射影直线和 $d_i+2b-q$ 个乘法群，再取不交并。由 Künneth，原直和是新簇第 $q$ 次上同调扭转 $b$ 后的直和项。这样只需对一个上同调群使用独立性。

固定扩域后，局部指数仍一致有界，充分大的 $\ell$ 上方惯性不变。因此下界继续成立，有限个剩余素数处由局部开性处理。联合像在覆盖的整点像内开。此后的每个固定有限扩域只给出闭的有限指数子群，仍然开，所以只可能改变有限多个局部投影。

若 $A\ne0$，取同时分裂 $A$ 上的作用并含有 $\exp(A)$ 次单位根的有限 Galois 域。完全分裂素数处的商群就是 $A$ 本身，故原群中不可能有 adelic 开像。若 $A=0$，则 $G^\sharp=G$，得 Serre 的结论。连通单值假设保证扩域前的像已在 $G$ 内，故开性回到原底域。

## 6. 有限生成域、直和项与混合情形

将光滑射影族铺开到常数域上的光滑几何连通底。几何单值固定有理 $G$ 不变张量，由固定部分定理它们在所有纤维保持 Hodge 型。沿路径的 Hodge 余特征标落在 $G$ 中，且共轭类型不变，因为固定权列表只允许有限多个闭的半单轨道。

固定一个辅助素数 $r$，把该处紧像记为 $C$。取开正规且拓扑有限生成的子群 $N$，使它是有限 $r$ 群的逆极限，其 Frattini 子群 $\Phi(N)$ 开且正规。Hilbert 不可约性给出一个闭点，使纤维像满射到 $C/\Phi(N)$。于是它与 $N$ 的交满射到 $N/\Phi(N)$，纤维像就是 $C$。由有理比较，该纤维的 Mumford–Tate 群仍是 $G$，并且 $B$ 不变。

扩张常数域后，闭点给出截面，其像已在覆盖整点像内开。这提供下界。为证明上界，把几何基本群的像投到所有好素数处第 2 节商群的乘积。这个像是拓扑有限生成的交换群，且被固定整数 $\exp(A)$ 消去，因此有限。取核并处理有限个坏素数就能使整个像落入所要求的群，同时保留截面给出的开子群。

若 $G\to R$ 满射， $G^\sharp\to R$ 的基本群像恰为投影 Hodge 类的共轭所生成的格。除去核的单位连通分支后，得到的中心同源正是 $R^\sharp\to R$。所以 $G^\sharp\to R^\sharp$ 核连通，在所有充分大素数处整点满射。由此结论传到相容的张量子商。借助射影直线的二次上同调及其对偶可处理 Tate 扭转。对光滑固有簇，取光滑射影的次数一修改，用拉回与推出分裂上同调。

最后，对有理混合 Nori 动机，另假设分次对象来自上述相容子商，且联合像与幺幂根的交在幺幂根的有限阿代尔点内开。令 $R$ 为权分次对象的 Mumford–Tate 群。用 Levi 分解和核像指数公式便得，经过有限扩域，整个联合像开当且仅当权分次对象 Hodge 极大。这部分依赖 [Goel 混合稿的额外输入](https://github.com/david44hello/paper_integral-mumford-tate-mixed-motives/blob/c9be9f38715cc2fa10a478012118efa5591d67e1/integral_mumford_tate_mixed_motives_v5.tex#L82-L101)，纯情形不需要该输入。

## 附录的另一条证明

独立的[定理 F](frobenius.md)说明还可以用群内的 Frobenius 共轭类比较替代输入 2 的局部周期等式。仍须假设复周期轨道给出代数主齐性空间。以下给出其算术步骤，完整的附加假设见附录第 1、6 节。

固定整数 $m>1$。对数域 $F$ 取足够大的有限 Galois 域 $E/\mathbb Q$，包含 $F$ 的正规闭包、 $m$ 次单位根和所需的分裂域。令 $M$ 为按 $F$ 的各嵌入标记的 $\mu_m$ 的直和， $C=\Pi\otimes\mu_m$。若 $[\mu]$ 在 $F$ 上不变，则有等变映射

$$
P:M\to C,\qquad
[\sigma|_F]\otimes\zeta\longmapsto-\sigma[\mu]\otimes\zeta .
$$

在大系数素数 $h$，记 $\theta$ 为 $E$ 中所选素点对应的算术 Frobenius。局部互反取一致化元对应算术 Frobenius 的约定。由中心同源和剩余单位群的 Kummer 映射，惯性给出 $e_h:M_\theta\to C_\theta$，下标表示取余不变量。定理 F 得到的是映射等式 $e_h=P_\theta$。

选取度一素点 $v=(\alpha)$，使 $q=Nv$ 在 $E$ 完全分裂，且满足固定射线条件与强正则性。以 $m\Pi$ 对应的中心覆盖提升 $v$ 的 Frobenius 共轭类。强正则性保证所有提升的共轭类构成 $C$ 的主齐性空间，给出 $d_v\in H^1(\mathbb Q,C)$。令 $z_\alpha\in H^1(\mathbb Q,M)$ 为生成元的 Kummer 类。由整体互反，在任意允许的系数素数上， $d_v$ 的 Frobenius 值等于 $e_h$ 作用于 $z_\alpha$ 的 Frobenius 值。

在 $E$ 上两个类都是同态。由完全分裂处的 Chebotarev 定理， $\ker z_\alpha\subseteq\ker d_v$。在 $q$ 上方选定的局部惯性中，生成元仅在一个嵌入坐标有赋值一，故 $z_\alpha$ 取遍该坐标的 $\mu_m$。由晶体 Frobenius 的整分解 $b_v\mu(q)\in G(\mathbb Z_q)$， $d_v$ 在同一个惯性群上恰为 $-[\mu]$ 作用于此坐标。取共轭便确定所有坐标。因此 $d_v-Pz_\alpha$ 来自 $H^1(\mathrm{Gal}(E/\mathbb Q),C)$。

最后对任意给定的 $h$，再取一个在 $E$ 中具有相同实际 Frobenius 的辅助素数 $h'$。可在挑选同一个 $v$ 时使 $z_\alpha$ 在 $h$ 处取任意指定值，而在 $h'$ 处取零。上述来自有限群的差值在两处相等，由 $h'$ 处知它为零。这就证明了 $e_h=P_\theta$，也覆盖非分裂素数。

在应用中令 $m$ 同时被局部指数上界的阶乘和 $A$ 的指数整除。取商后所得到的像便足以恢复第 4 节的整点等式。这一路线不使用 GRH。它要求原群内的有理稳定共轭类、与晶体 Frobenius 的相容性及整除性，不能只凭原表示中相同的特征多项式来使用。
