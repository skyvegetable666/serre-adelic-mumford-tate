# A second proof from Frobenius classes and local divisibility

This supplement proves a reciprocity formula for the **map** on inertial residue classes, including at nonsplit coefficient primes. Its inputs differ from those of Lemma 3 in the [paper](main.pdf). It uses a common geometric conjugacy class in the reductive group itself and a local factorization at the residue characteristic. Neither follows merely from equality of characteristic polynomials. Section 6 gives their proposed geometric source. The hypotheses are explicit so this argument is independent of the filtered period assertion (II) of the paper.

## 1. The statement

Fix a positive integer $m>1$. Let $F$ be a number field with an inclusion in $\overline{\mathbb Q}$, $G/\mathbb Q$ a connected reductive group, $\Pi=\pi_1(G)$ and $\mu$ a geometric cocharacter of $G$. Assume the class $[\mu]$ is fixed over $F$. Put

$$
 J=\mathrm{Hom}(F,\overline{\mathbb Q}),\qquad
 M=\bigoplus_{j\in J}\mu_m,\qquad
 C=\Pi\otimes_{\mathbb Z}\mu_m .
$$

We use additive notation for finite Galois modules. The action on $M$ permutes the labels and acts on the roots of unity. Define the equivariant homomorphism

$$
 P:M\longrightarrow C,\qquad
 P([j]\otimes\zeta)=-\sigma[\mu]\otimes\zeta,\quad
 j=\sigma|_F . \qquad (F1)
$$

Choose a finite Galois extension $E/\mathbb Q$ containing the normal closure of $F$, a splitting field for $G$, the definition of $\mu$ and $\mu_m$. Write $D=\mathrm{Gal}(E/\mathbb Q)$. For an arithmetic Frobenius $\theta$ put $M_\theta=M/(\theta-1)M$ and likewise for $C$. Let $G^{[m]}\to G$ be the central cover corresponding to $m\Pi$. The kernel has geometric points $C$, as verified below.

Consider a system $\rho_h$ of representations of $\mathrm{Gal}(\bar F/F)$ with values in $G(\mathbb Q_h)$, indexed by rational primes $h$. At all sufficiently large $h$ assume the following.

* The image lies in $K_h=G(\mathbb Z_h)$ for good models, and is unramified away from the primes above $h$ and a fixed finite set of places. At one fixed auxiliary coefficient the image is Zariski dense.
* At each good degree-one $v$ of $F$ with norm $q$ sufficiently large and split completely in $E/\mathbb Q$, the semisimple parts of **geometric** Frobenius for all retained $h\ne q$ belong to one geometric $G$-conjugacy class stable over $\mathbb Q$. The same class contains the semisimple part of $b_v\in G(\mathbb Q_q)$ after scalar extension at a place $w$ of $E$ over $v$. In particular, the class has a representative over $\overline{\mathbb Q}$.
* With the inclusion of coefficients into $\mathbb Q_q$ given by this $w$, we have

$$
                         b_v\,\mu(q)\in G(\mathbb Z_q). \qquad (F2)
$$

In the first bullet take the auxiliary coefficient among the retained primes. Enlargements of $E$ are made before these hypotheses are applied. A comparison giving (F2) only after a change by an integral conjugation suffices, with the cocharacter changed by the same conjugation.

Let $\partial_h$ denote the boundary for $G^{[m]}\to G$. At large $h$, its restriction to $K_h$ has unramified values, identified by arithmetic Frobenius with $C_\theta$. Use local reciprocity normalized by sending a uniformizer to arithmetic Frobenius. On the units above $h$ take the sum of the composites of reciprocity with $\partial_h\rho_h$. Identify the source modulo the image of the power map $u\mapsto u^m$ with $M_\theta$ by Kummer theory. This gives the map $e_h:M_\theta\to C_\theta$.

**Theorem F.** Under these hypotheses, for every sufficiently large $h$ and every labeling by a place of $E$ over $h$,

$$
                              e_h=P_\theta . \qquad (F3)
$$

In this assertion $m$ is fixed. There is no density qualification on $h$, no real-place hypothesis and no GRH. We do not assume local period compatibility at $h$.

## 2. The central boundary

On the lattice $Y$ of any geometric maximal torus, the cover corresponds to the sublattice $Y'$ over $m\Pi$, with $Y/Y'=\Pi/m\Pi$. For $y\in Y$ lift $my$ to $Y'$, and evaluate it on $\zeta\in\mu_m$. This gives the asserted identification of the kernel with $C$. Indeed in Smith coordinates an inclusion $d\mathbb Z\subset\mathbb Z$, $d\mid m$, gives the map $\zeta\mapsto\zeta^{m/d}$ in the covering coordinate. It induces an isomorphism from $\mu_m/d\mu_m$ onto $\mu_d$. These maps are independent of torus choices by conjugation and of Weyl choices by the definition of $\Pi$.

For any field of characteristic zero, the boundary of a point $g$ is given by $\tilde g^{-1}\sigma(\tilde g)$ on a geometric lift. It is a homomorphism into first cohomology by centrality. At a good $h\nmid m$, the cover extends over $\mathbb Z_h$ with finite étale kernel, so an integral point has unramified boundary and there is an isomorphism

$$
 K_h/\mathrm{im}\,G^{[m]}(\mathbb Z_h)\ \simeq\
 H^1(\mathbb F_h,C)=C_\theta .
$$

Use Lang's theorem on the connected covering group and smooth lifting. The denominator is also $D_h K_h^m$, where $D_h$ is the image of the simply connected derived group and powers mean the subgroup generated by powers. Indeed in the auxiliary tori of Lemma 2 of the paper the lattice above $m\Pi$ is $X_\ast(Z)+mX_\ast(S)$ inside $X_\ast(S)$. Thus $Z\times S$ maps onto the new torus with connected kernel and surjects on integral points. This proves the description in the quotient by $D_h$.

For the restriction of scalars of $\mathbb G_m$ from $F$ to $\mathbb Q$, the kernel of multiplication by $m$ has geometric points $M$. Its integral units at $h$ modulo powers identify with $H^1(\mathbb F_h,M)=M_\theta$ in the same way. This identification automatically handles every residue degree.

## 3. A global class attached to one Frobenius

In this section and the next, restrict to $v$ in the hypotheses with two further properties.

1. Its class is strongly regular semisimple, meaning that the full geometric centralizer is a torus.
2. We have $v=(\alpha)$ with $\alpha$ totally positive at real places and congruent to one modulo a fixed modulus $\mathfrak m$ supported at the bad places and above $m$. The modulus is deep enough to place such a generator in the image of the local power map $u\mapsto u^m$ there. Only the fixed ramification set and $m$ matter for this requirement.

Section 5 will produce these primes with additional prescribed residues. Strong regularity implies that the operators themselves are semisimple, since a commuting unipotent must be trivial.

The geometric conjugacy classes of lifts of this single class to $G^{[m]}$ form a torsor under $C$. In fact choose a representative and a lift. Any two lifts over that representative differ by the kernel. A conjugator between two of them projects into the centralizer torus. Its preimage under the central isogeny is again a torus, so it commutes with the chosen lift and cannot identify different lifts. This proves simple transitivity. Rational stability of the original class gives a Galois action on this torsor and hence a class

$$
                           d_v\in H^1(\mathbb Q,C).
$$

No rational representative is required. In any completion with a rational representative the restricted class is exactly the central boundary of that representative, by using its chosen lift to compute the cocycle.

Let $z_\alpha\in H^1(\mathbb Q,M)$ be the Kummer class of $\alpha$ in the restriction-of-scalars torus. Equivalently choose roots $r_j$ satisfying $r_j^m=j\alpha$. At any retained $h\ne q$ away from the fixed modulus both classes are unramified. Write $\mathrm{ev}_h$ for their values on arithmetic Frobenius modulo $(\theta-1)$. Global reciprocity gives

$$
               \mathrm{ev}_h(d_v)=e_h(\mathrm{ev}_h(z_\alpha)). \qquad (F4)
$$

Indeed the principal idèle contributes zero. At $v$ the generator is a uniformizer and gives arithmetic Frobenius. Moving this term to the other side gives the geometric Frobenius used in $d_v$. At the fixed bad places the values are of the form $u^m$ and contribute zero to the quotient killed by $m$. The remaining contributions are exactly the units over $h$.

## 4. Determine the class over the splitting field

On $\mathrm{Gal}(\overline{\mathbb Q}/E)$ both cocycles become homomorphisms, equivariant for $D$ by the cocycle identity. We claim

$$
      \ker(z_\alpha|_E)\ \subseteq\ \ker(d_v|_E). \qquad (F5)
$$

Take the finite Galois extension of $\mathbb Q$ cut out over $E$ by their joint kernel. Each element over $E$ with $z_\alpha=0$ is an actual Frobenius at some place above an arbitrarily large rational prime split in $E$, by Chebotarev and choice of the place. At this coefficient (F4) gives $d_v=0$ in $C$, proving (F5).

Now work at the chosen $w\mid v$. Since $q$ splits completely in $E$, the valuation of $j\alpha$ there is one at the inclusion label and zero elsewhere. Indeed the embeddings of $F$ give distinct places at this split prime and only $v$ divides $(\alpha)$. Thus the image of inertia under $z_\alpha$ is the whole $\mu_m$ in the inclusion coordinate, through the Kummer character of $q$. Here $q\nmid m$, roots of units are unramified, and $X^m-q$ is Eisenstein. Conjugating gives surjectivity of $z_\alpha|_E$ onto $M$.

By (F2) the boundary of $b_v$ on this inertia is the boundary of $\mu(q)^{-1}$. By §2 it is $-[\mu]$ applied to the same Kummer character. Therefore the homomorphism $M\to C$ through which $d_v|_E$ factors by (F5) agrees with $P$ on the inclusion coordinate. Equivariance gives agreement on every coordinate. We have proved

$$
 d_v-Pz_\alpha\ \in\ \mathrm{im}\left(H^1(D,C)\to H^1(\mathbb Q,C)\right). \qquad (F6)
$$

The last step is inflation-restriction. The residual class in (F6) may depend on $v$. Its vanishing on the group over $E$ alone does not suffice for nonsplit coefficients.

## 5. Two coefficients with the same Frobenius in the fixed field

Fix a large coefficient $h$ with actual Frobenius $\theta$ in $D$ at a chosen place. Choose a distinct large $h'$ with a place of the **same** actual Frobenius, by Chebotarev. Avoid the auxiliary dense coefficient and all fixed bad primes. For any $x\in M_\theta$ we may select a single $v=(\alpha)$ as in §3 with $q$ split completely in $E$ and

$$
             \mathrm{ev}_h(z_\alpha)=x,\qquad
             \mathrm{ev}_{h'}(z_\alpha)=0. \qquad (F7)
$$

Here are the details of the selection. Include in $\mathfrak m$ all places over primes ramified in $E$, with the positivity condition at infinity. Choose an integral element $\beta$ with the required residues at the primes above $h,h'$, equal to one modulo the fixed finite part and positive at all real places. This uses the Chinese remainder theorem and weak approximation. Take the ray class of $(\beta)$ for the modulus additionally including the primes above $h,h'$ to exponent one. The class acts trivially on the intersection of the ray field with $E$. Indeed in this abelian intersection over $F$ the principal idèle formula computes the class from the local units at the modulus. The new places are unramified in $E$, and the original finite part may be chosen in advance deep enough for the maximal abelian subextension of $E/F$. Hence the class lifts to an automorphism of the compositum acting trivially on $E$.

The preimage of these requirements in the absolute Galois group of $F$ is a nonempty open coset. Its image at the auxiliary dense coefficient is Zariski dense because $G$ is connected and the subgroup has finite index. It meets the nonempty Zariski open of elements with torus centralizer and regular semisimple part. This open can be defined on a maximal torus by excluding root kernels and all nontrivial Weyl fixed loci. The local condition is open and invariant under conjugacy and inversion. Shrink to a finite Galois condition, allowing conjugates. Chebotarev gives positive density of prime ideals and we can take one of degree one away from all excluded places. Since its Frobenius in $E/F$ is trivial and its residue degree over $\mathbb Q$ is one, the rational prime $q$ splits completely in the Galois extension $E/\mathbb Q$. Equality of ray classes gives a generator $\alpha$ with the required congruences and signs. This proves (F7).

Evaluate (F6) at $h'$ first. By (F4) and (F7) its value in $C_\theta$ is zero. An inflated class has the same value there at $h$ since the actual Frobenius in $D$ is identical. Now (F4) and (F7) at $h$ give $e_h(x)=P_\theta(x)$. This holds for every $x$, proving Theorem F. The extra coefficient removes the dependence on the particular inflated class without any uniformity in $v$. $\square$

## 6. Geometric input and application to the adelic image

Here is a sufficient set of assumptions for applying this proof to projective cohomology. Take (I) of the [paper](main.pdf). Over the number field of the specialization retain the algebraic period torsor in §6(a) of the paper. Instead of §6(b), use the following crystalline and étale class assertion.

* For the same joint system, the geometric Frobenius conjugacy classes in $G$ agree across the prime-to-residue-characteristic realizations and are rationally stable. The linear crystalline Frobenius at a split degree-one place, transported back by an algebraic point of the period torsor, lies in $G$ and has semisimple part in that same class.

This is the geometric interpretation needed from [LocalClass and NativeResults.frobenius](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/NativeDefs.lean#L39-L72). Compare [Henriksson, §4.1](https://hexagonmath.org/pdf/2612.10554v1#page=23). We use the assertion after the common extension giving connected monodromy and with the place on that field fixed. As in the main paper we have not certified the archive interpretation. The statement requires the actual linear crystalline Frobenius in de Rham coordinates. A comparison only of spectra, or a class only up to permutation of factors in a larger disconnected group, is insufficient.

For clarity we also specify the integral crystalline input used to obtain (F2). In a fixed good de Rham lattice $L$ at a large split prime assume the usual small-degree strong divisibility formula for the smooth projective generators,

$$
 \Phi(\mathrm{Fil}^a L)\subseteq q^a L,\qquad
 \sum_a q^{-a}\Phi(\mathrm{Fil}^a L)=L .
$$

Here $\Phi$ is the linear crystalline Frobenius over $\mathbb Z_q$ and the filtration is the integral Hodge filtration. This is the unramified Fontaine–Laffaille range, with all cohomological degrees below $q-1$ and with torsion excluded. For the crystalline formulation see [Li–Liu, comparison with Fontaine–Messing theory](https://ems.press/content/serial-article-files/49908). One may take the displayed integral equalities themselves as an explicit hypothesis. We give the deduction from them to avoid relying just on a Newton polygon bound.

Choose an algebraic point $Q$ of the period torsor and a cocharacter $\mu$ splitting the pulled-back Hodge filtration. The complex comparison gives the required conjugacy type, as in Lemma 3 of the paper before the use of the local period equality. Enlarge $E$ so both are defined there. Outside finitely many primes the chosen bases, $Q$ and its inverse, the weight decomposition and the equalities of filtered subspaces spread out integrally. At $w$ write $L=\bigoplus L_a$ with $\mathrm{Fil}^a L=\bigoplus_{i\ge a}L_i$ in these transported coordinates. The endomorphism $b_v\mu(q)$ acts on $L_a$ by $q^{-a}b_v$. The displayed equalities show that these images lie in the lattice and generate it. Indeed terms from $L_i$ for $i>a$ at step $a$ are integral multiples of the terms at step $i$. Thus $b_v\mu(q)$ preserves the lattice bijectively. It lies in $G(\mathbb Q_q)$ and so belongs to $G(\mathbb Z_q)$ at good primes, proving (F2). This calculation uses integral information beyond equality of the total valuation.

**Deduction of Theorem 1.** Pass first to a field of independence with the local bound $c$, containing all fixed fields needed to label $[\mu]$. Choose $m>1$ divisible by $c!$ and $\exp(A)$, with $A=\Pi/B$ as in the paper. Now form $E$. There is no need to replace $F$ by $E$.

For all large $h$, both the local image and $K_h^\sharp$ contain $D_h K_h^m$. For the local image use the coset argument on page 5 and the abelian quotient of order at most $c$. For $K_h^\sharp$ use $m\Pi\subseteq B$. In $C_\theta$, the subgroup generated by inertia over $h$ equals the image of (F1) on coinvariants, by Theorem F. This is precisely the image of $K_h^\sharp$. Indeed (F1) has image the image of $B\otimes\mu_m$ in $C$, and the quotient on coinvariants is $(A\otimes\mu_m)_\theta$. The boundary map to this quotient is exactly the one for $G^\sharp\to G$ by the lattice description in §2 and the factorization of the covers. Its kernel in $K_h$ is $K_h^\sharp$ by Lang's theorem.

Consequently Proposition 4 of the paper holds with these alternative inputs. The proof of Sections 3–5 of the paper now applies. On further fixed finite extensions the inclusion of $D_h$ persists, and the relevant inertia groups are unchanged outside finitely many coefficients. This second deduction avoids the local period identity in hypothesis (II). It still uses recent unverified class and group comparison statements, as specified above.
