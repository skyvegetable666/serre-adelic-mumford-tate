# From a specified complex embedding to the adelic image

This supplement supplies the arithmetic step needed in [Theorem 9 of the specialization paper](specialization.pdf). Its conclusion is conditional on two earlier inputs. The first is OpenAI's [number-field theorem J](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/UniqueDefs.lean#L51-L91) with its intended geometric meaning. The second is the set of results from the monodromy paper specified in Part 2 below. It uses no assumption about uniform adelic indices over function fields.

**Attribution.** The argument for approximation by algebraic Hodge points is due to prior work. We follow [Henriksson, Lemma 26 and Proposition 27](https://hexagonmath.org/pdf/2612.10554v1#page=31) and the earlier work credited there, including the use of a moving column. We explain the application to one tuple of defining tensors. The use of (J) after this step gives a direct conditional deduction of the adelic conclusion. This is not an independent verification of (J) or the estimates in the monodromy paper.

## 1. A pointwise criterion

Let $K\subset\mathbb C$ be finitely generated over $\mathbb Q$, and spread a finite sum of smooth projective cohomologies over a smooth geometrically connected affine model $S$ over its number field of constants. The inclusion of $K$ defines a complex point $x$ generic over $\overline{\mathbb Q}$. Fix a simply connected analytic neighborhood with a Betti marking. Let $M$ be its Mumford–Tate group at $x$.

Choose finitely many rational Hodge tensors cutting out $M$ by pointwise stabilization. Such a list exists by tensor reconstruction for a faithful representation of a reductive group and Noetherianity. Include the weight summands separately. Only terms of weight zero can contribute to invariant tensors, and projections to the summands from the original direct sum are Hodge maps. After clearing denominators, put the list in one integral vector $h$ of a polarizable weight-zero variation $T$ built out of tensor words and direct sums.

Under (J), the following three assertions are equivalent.

1. Points $b\in S(\overline{\mathbb Q})$ where the flat continuation of $h$ is Hodge accumulate at $x$. In dimension zero allow the point itself.
2. At one prime $r$, connected algebraic monodromy at the generic point in the given marking equals $M_{\mathbb Q_r}$.
3. The generic adelic image is commensurable with the image of a compact open subgroup under the Hodge-maximal cover of $M$.

The equivalence of 2 and 3 is Theorem 9. For 2 to 1, the arithmetic image on $h$ at $r$ is finite. The topological monodromy orbit is therefore finite, since the matrices and $h$ are rational in this marking. Pass to the finite étale cover stabilizing it. The fixed-part theorem for polarizable variations makes the flat continuation Hodge everywhere, hence also at nearby algebraic points. See [Deligne, Théorie de Hodge II, §4.1](https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf).

For 1 to 2, by [Cattani–Deligne–Kaplan, Corollary 1.2](https://arxiv.org/pdf/alg-geom/9402009#page=2), the marked Hodge germ is algebraic over $\mathbb C$. If it is proper, some nonzero $f\in\mathbb C[S]$ vanishes on it locally. Expand $f=\sum_i c_i f_i$ in a finite list of coefficients $c_i$ linearly independent over $\overline{\mathbb Q}$, with $f_i\in\overline{\mathbb Q}[S]$. Every nearby algebraic point from 1 annihilates every $f_i$. By continuity so does $x$. Genericity forces each $f_i=0$, a contradiction. Thus $h$ is Hodge on a neighborhood. Its holomorphic projection modulo the zeroth Hodge filtration vanishes identically on the connected universal cover by analytic continuation. Rationality and weight zero give type $(0,0)$ throughout.

Choose a closed point $s$ preserving the full arithmetic image at $r$ by the Frattini and Hilbert argument of Lemma 5. Write $M_s$ in the transported marking. By (J), $M_s$ over $\mathbb Q_r$ is the connected generic monodromy group. Since $h$ remains Hodge, $M_s\subseteq M$. For the converse, every algebraic fiber in every path marking has connected $r$-adic group inside this same generic group. By (J) its Mumford–Tate group lies in $M_s$ by scalar descent. Algebraic points are analytically dense by local étale coordinates. Continuity of the Hodge homomorphism gives $M\subseteq M_s$. This proves 2, with no assumption that the initially chosen embedding is very general.

## 2. Exact arithmetic inputs for assertion 1

We use the following results in [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex), pinned to the same revision as (J). We assume their validity for the indicated geometric systems.

* [§§4.1–4.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1668-L1722) give an algebraic family of lifted components at increasing scales $k$ with a sheet inside distance $\exp(-\omega_k)$ of $x$, where $\omega_k/k\to\infty$. [Lemma 4.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1780-L1823) supplies conjugate embeddings for every lift to a connected finite étale cover of degree $d$. For a fixed $\alpha_0<1$ the least packet mass $\delta$ and the height $H$ of the projected point satisfy $1+H+\log k\le\delta d k^{\alpha_0}$. The [transport rule](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1854-L1879) applies to finite markings.
* The [rules of §5.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2057-L2102) allow addition and subtraction of arrows and passage to subgroup and quotient residues. An arrow is tested by equality of two limiting sizes via pushforward and join. [Lemma 5.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2132-L2168) gives preservation of size by an injection. The [digit convention](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2193-L2206) reverses subgroups and quotients on passing from labels to the underlying finite groups.
* [Theorem 5.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2314-L2355) supplies stability and functoriality of flag states. [Theorem 5.5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2580-L2658) gives comparison of a bounded list of prescribed measurements between packets and the [standard profile](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2546-L2559) for the Hodge states. For these inputs, each band of negative label positions has the cold state, of size zero, and a nonnegative band has the hot state, of size $\lim\log|A|/\log k$ on the underlying finite group $A$.
* [Theorem 6.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2700-L2756) bounds the index of an arithmetic orbit lattice in its saturation by $k^{o(1)}$ for a fixed vector. The group used below is the arithmetic image of the lifted component **before** the cover marking a column.

## 3. The finite test and the index

For positive-dimensional $S$, take a regular coordinate transcendental at $x$, as required by the approximation construction. Put $U=\mathbb Q(0)\oplus T$, choose an integral marking $\Lambda$ of rank $n$ and write $v=(1,h)$. Use the comparison simultaneously for the unit, $U$ and a Tate twist of its dual with all Hodge indices nonnegative. This last system is required in the orbit theorem. Poincaré duality represents the dual factors by cohomology and twists. The Hodge flags are algebraic and satisfy Griffiths transversality. Make all fixed extensions, shrinkings and finite étale level choices first, including triviality of the arithmetic action modulo four on $\Lambda$. Take a chosen lift of $x$. Shrinking over the algebraic numbers retains $x$, and finite étale lifting preserves the local germ.

Let $\Gamma_k$ act on $\Lambda_2=\Lambda\otimes\mathbb Z_2$ as in the last input. Choose $\alpha_0<\alpha<1$, $0<2n\epsilon<\alpha-\alpha_0$ and $s=\lfloor\epsilon\log_2 k\rfloor$. Suppose infinitely often some element moves $v$ by a vector of minimum coordinate valuation at most $s$. For $g=1+4A$, the difference $(g^2-1)v=2(1+2A)(g-1)v$ gains exactly one in valuation. Thus we can choose $g_k$ with

$$
                 (g_k-1)v=2^s w_k,\qquad w_k\notin 2\Lambda_2 .
$$

The connected cover for the orbit of $v$ modulo $2^{2s}$ has degree at most $2^{2sn}\le k^{2n\epsilon}$. Keep the packets marked by $v$ and $g_kv$. They satisfy $1+H+\log k\le\delta k^\alpha$. Choose $\max(7/10,(1+\alpha)/2)<\beta_-<\beta_+<1$ as in Theorem 5.5. These choices and the two measurements below precede selection of embeddings and grids. Work along a nonprincipal ultrafilter on the supposed bad subsequence.

Use the band of label positions $[-s,s)$ in binary digits, in the normalization by $\log k$. Let $X,Y$ be the unit and $U$ states and $f$ the column prescribed by the arithmetic marking on both real copies. Compare the sizes of $Y$ and $Y\vee f_!X$, where $f_!$ denotes pushforward. The operations and generator ranks are bounded and the group orders have logarithm $O(\log k)$. At either chosen embedding the fixed local column $v$ is an arrow. Indeed both flags at the projected point differ from the flags at $x$ by $O(\exp(-\omega_k))$, by holomorphicity on the chart. This meets both stability bounds of Theorem 5.2 since $\beta_+<1$. At $x$ the fixed integral column preserves the weights and flags. The transported sizes agree between packets. Thus at the second embedding $g_kv$ is an arrow too.

Subtract the two columns there. The resulting map kills the subgroup of multiples of $2^s$ on the source and lands in that subgroup on the target. Passing to the quotient on the source and subgroup on the target gives two copies of the injection

$$
  \mathbb Z_2/2^s\mathbb Z_2\ \longrightarrow\
  2^s\Lambda_2/2^{2s}\Lambda_2,\qquad b\longmapsto 2^s b w_k .
$$

The source quotient corresponds to the upper digits and has hot size $2\epsilon$ counting both copies. The target subgroup corresponds to the lower digits and has cold size zero. An injective pushforward cannot lose this positive size. This contradiction shows that $\Gamma_k v\subseteq v+2^s\Lambda_2$ eventually.

Let $A_k$ be the $\mathbb Z_2$-span of the orbit and $B_k$ its saturation. The congruence gives $A_k\subseteq\mathbb Z_2v+2^sB_k$ by saturation. The first coordinate makes $v$ primitive in $B_k$. Completing it to a basis gives

$$
 2^{s(\mathrm{rank}\,B_k-1)}\le[B_k:A_k]\le k^{o(1)}.
$$

Thus the rank is one. Every translate has first coordinate one, so every translate equals $v$. Apply the return lemma on the trivial cover of the lifted component. At the resulting algebraic point on the sheet the Galois image over its field of definition fixes $v$. The group identity supplied by (J) for the underlying joint projective cohomology implies that its Mumford–Tate group fixes $v$. Hence $h$ is Hodge there. These points converge to $x$, proving assertion 1 under the stated inputs.

## 4. Conclusion and limits

Under (J) and the inputs in Part 2, the three conditions hold for every prescribed embedding. The quotient argument in [§5 of the cover paper](main.pdf) passes the assertion to Tate twists, compatible tensor subquotients and smooth proper cohomology. In particular, for connected monodromy and Hodge maximality this gives the conditional conclusion of [Serre's Conjecture 2.5](https://arxiv.org/pdf/1508.06426#page=5) over the original field. The number-field criterion and the Hodge persistence argument both have earlier sources. This supplement identifies how to combine them and which comparison is needed at each step.
