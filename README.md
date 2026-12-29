# The adelic Mumford–Tate image and the Hodge-maximal cover

**Conditional research notes · 29 December 2026 · Independent review pending**

[Paper, 9 pages](main.pdf) · [LaTeX](main.tex) · [中文证明](proof-zh.md) · [Frobenius proof](frobenius.md) · [Sources and prior work](sources.md) · [Finite checks](check_quotient.py)

**Prior work correction.** OpenAI’s [Theorem J](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/Spec.lean#L79-L104) already states a stronger exact image description over number fields, including the Hodge-maximality criterion. The initial search missed this declaration. The [source map](sources.md) gives its scope and explains the separate issue of prescribed embeddings over finitely generated fields. The proof here gives a different conditional route.

## A single trace table and graded periods

[Latest argument, 9 pages](graded.pdf) · [LaTeX](graded.tex) · [中文推导](graded-zh.md) · [Finite examples](check_graded.py) · [Source map](sources.md)

**What the reduction proves.** Theorem 1 gives an alternative route to the absolute image at a prescribed embedding. After rational comparison at one prime, use just the conjugation action on $\mathrm{End}(V)$ at one number-field fiber. Its trace rank controls the derived group. Common Frobenius polynomials recover the torus dimension. A direct argument with the geometric fundamental group handles the whole infinite product, independently of the one-prime specialization prediction.

**What still needs comparison.** Proposition 3 uses finitely many scalar Hodge–Tate pairings at each prime. It suffices that each row vanishes on its own set of extensions of positive Haar measure for the specified embedding labels. The measure lemma does not guarantee that such a set exists. Section 6 spells out the linear equations in the inverse period matrix that would suffice. Corollary 7 relies on the named SAC inputs, dyadic and prescribed-embedding results, and the geometric interpretation of the archive's `pPeriod` statement. It remains conditional.

## Trace ranks and specialization

[Prime-power transfer, 13 pages](transfer.pdf) · [LaTeX](transfer.tex) · [Adjoint criterion, 10 pages](adjoint.pdf) · [LaTeX](adjoint.tex) · [中文推导](trace-zh.md) · [Sources and scope](sources.md)

**Relative image.** Take a finite sum of cohomology groups of smooth proper families over a smooth geometrically connected variety over a finitely generated field of characteristic zero. Let $\Gamma$ be the simultaneous arithmetic image and $C$ the image at any scheme point. Under the scalar results from SAC I and II specified in [Section 2](transfer.pdf), Corollary 2 gives

$$
(\exists r,\ [\Gamma_r:C_r]<\infty)
\iff [\Gamma:C]<\infty
\iff (\forall p,\ [\Gamma_p:C_p]<\infty).
$$

This treats the [Cadoret–Kret prediction, §3.3.2.1](https://webusers.imj-prg.fr/~anna.cadoret/GG.pdf#page=6) conditionally. The argument does not require a Mumford–Tate comparison or the archive’s Theorem E. The key change from the earlier residual argument is that the modulus can grow through powers of a **fixed** prime. Theorem 1 then gives characteristic-zero trace rank comparison at every prime, including the starting prime, and residual comparison at all sufficiently large primes. The proof uses exact Frobenius power traces.

**What holds independently of SAC.** Theorems 1 and 12 of the [adjoint paper](adjoint.pdf) characterize joint openness by rational and residual trace ranks. The difference between the ranks for the normalizer Lie algebra and the centralizer detects a diagonal subgroup that the geometric adjoint representation alone can miss. Section 7 uses only the full endomorphism representation for arithmetic comparison. The transfer between primes is a separate step.

**Earlier absolute argument.** Theorem 9 of the [transfer paper](transfer.pdf) gives a second deduction of the Hodge-maximal cover result for smooth projective cohomology. In addition to SAC it requires rational Mumford–Tate comparison at one prime for the specified complex embedding and comparison of the defining Hodge tensors at one number-field point. This route removes the assumed uniform local index bound. Lemma 10 and Corollary 11 derive the Hodge inputs conditionally from dyadic orbit rationality, the marked vector and subspace comparisons, and Hodge persistence at the prescribed point. The deduction covers smooth proper cohomology and Tate twists. These additional comparisons are not consequences of the trace criterion. [Section 8 of the source map](sources.md) records the dependence on earlier work. This is not an unconditional proof of Serre’s conjecture.

**Review priorities.** Check Lemmas 4–5 and Proposition 8 of the transfer paper for the refinement, family bounds and prime-power kernel construction. Lemmas 5–6 and Corollary 13 of the adjoint paper justify the passage from ranks to the actual joint image. Both papers are research drafts. No independent certification or claim of priority is intended.

## Earlier approach to the Cadoret–Kret question

[Adelic Galois genericity from one prime, 11 pages](specialization.pdf) · [LaTeX](specialization.tex) · [中文推导](specialization-zh.md) · [Prescribed embeddings](prescribed-embedding.md) · [Finite checks](check_specialization.py)

Take a smooth projective family over a smooth geometrically connected variety over a finitely generated field of characteristic zero. Let $\Gamma$ be its simultaneous Galois image in one cohomological degree, and let $C$ be the image at any scheme point. Write $L$ for connected algebraic monodromy. Under the two number-field hypotheses E1 and E2 of the specialization paper, Theorem 1 proves

$$
\left(\exists r,\ \dim L(C_r)=\dim L(\Gamma_r)\right)
\quad\Longleftrightarrow\quad [\Gamma:C]<\infty.
$$

This covers the prediction in [Cadoret–Kret, §3.3.2.1](https://webusers.imj-prg.fr/~anna.cadoret/GG.pdf#page=6) and also treats complements of relative strict normal crossings divisors. The proof uses a common rational algebraic group and fixed-degree residual equations at one number-field specialization. These are explicit assumptions drawn from [Theorem E](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/E/BaseDefs.lean#L85-L124). The relative theorem does not assume Theorem J. Section 5 gives alternatives to E2 in the reductive case via Larsen maximality or one fixed tensor trace table. Neither alternative proves the required input.

Proposition 7 gives a finite quotient that detects equality of the **joint** images after omitting finitely many primes. In a separate application, Theorem 9 assumes the number-field result J and reduces the absolute adelic statement to rational comparison at one prime for the prescribed embedding. The [supplement](prescribed-embedding.md) supplies that comparison under the arithmetic return, flag comparison and orbit-index statements of the monodromy paper, following Henriksson’s Hodge persistence argument.

## The absolute image and the cover

For a fixed variety, a bound on each local Galois index leaves open the possibility of a missing coset at infinitely many primes. This note computes those cosets under two explicit inputs. The resulting criterion applies to Serre’s [adelic Mumford–Tate conjecture](https://arxiv.org/pdf/1508.06426#page=5) and to [Lin’s Conjecture 5.2.8](https://arxiv.org/pdf/2510.10403#page=23) when Hodge maximality fails.

### Main result of the cover paper

Take a finite sum of cohomology groups of smooth projective varieties over a finitely generated field of characteristic zero with a chosen complex embedding. The conclusion passes to smooth proper cohomology, Tate twists and compatible tensor subquotients. Let $G$ be the Mumford–Tate group and $\mu$ its Hodge cocharacter. Put

$$
\Pi=\pi_1(G),\qquad
B=\sum_{\sigma\in\mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)}
\mathbb Z\,\sigma[\mu],\qquad A=\Pi/B.
$$

Retain the torsion of the algebraic fundamental group. Let $f:G^\sharp\to G$ be the connected central isogeny corresponding to $B$.

**Theorem 1.** Assume the uniform local-index and filtered period comparison hypotheses in the paper. After one finite extension the simultaneous Galois image is contained and open in the integral image of $f$. For every sufficiently large prime $\ell$, with $\theta_\ell$ acting by arithmetic Frobenius on $A$,

$$
\Gamma_\ell=f(G^\sharp(\mathbb Z_\ell)),\qquad
G(\mathbb Z_\ell)/\Gamma_\ell\simeq A/(\ell\theta_\ell-1)A.
$$

The same conclusion holds over every further fixed finite extension, with a possibly different finite exceptional set. Thus the image is open in $G(\mathbb A_f)$ precisely when $A=0$. If the original algebraic monodromy groups are connected and $A=0$, openness holds over the original field. Corollary 5 gives the density of each quotient type. Corollary 7 gives a mixed-motive criterion under additional hypotheses on the graded object and unipotent radical.

For the Tate line $\mathbb Q(2)$, $A=\mathbb Z/2$ with trivial action. The local quotient has order two at every sufficiently large odd prime. For $\mathbb Q(1)$ it is trivial. This distinguishes a bounded local index from adelic openness.

### A separate reciprocity argument

[Theorem F](frobenius.md) computes the map from local residue units modulo a fixed integer $m$ to the central quotient at every sufficiently large coefficient prime, including nonsplit primes. This alternative replaces the filtered local period assertion with a common rational geometric Frobenius class, its crystalline realization, and an integral divisibility condition. It uses one degree-one prime ideal with prescribed residues at two coefficient primes having the same Frobenius in a fixed finite extension. Its class comparison input also requires independent review.

### Inputs and verification status

* [Goel’s local-index statement](https://github.com/david44hello/paper_integral-mumford-tate-arithmetic-brauer-groups/blob/7b6b4bf51b87889f38aa623505723f73c1c6addf/paper/integral_mumford_tate_arithmetic_brauer_groups_v3.tex#L72-L90) is used for joint projective systems. Section 6 explains the alternative via Larsen maximality and local openness.
* For the second input we use a proposed geometric reading of [two internal comparison fields](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/NativeDefs.lean#L68-L72) in OpenAI’s arithmetic tensor geometry archive. The [source map](sources.md) specifies the required period matrix, filtration and embeddings. Rational monodromy comparison alone does not give this step.
* The mixed consequence additionally uses [Goel’s simultaneous unipotent statement](https://github.com/david44hello/paper_integral-mumford-tate-mixed-motives/blob/c9be9f38715cc2fa10a478012118efa5591d67e1/integral_mumford_tate_mixed_motives_v5.tex#L82-L101) and a compatible presentation of the graded object.

The cover paper proves an implication with the hypotheses in Section 1. The specialization paper states its own inputs separately. The cited recent proofs and their formal-to-geometric interpretation have not been independently certified here. The adelic result itself has no Lean verification in this repository. No priority claim is made. The draft and checks were developed with AI assistance.

### Reproduce

Run the following from the repository root with Python 3.9 or newer and a standard TeX Live installation.

~~~sh
python3 check_quotient.py
python3 check_specialization.py
python3 check_adjoint.py
python3 check_transfer.py
python3 -B check_graded.py
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex specialization.tex adjoint.tex transfer.tex graded.tex
~~~

The first program compares two finite presentations of integral quotients. The second checks commutator curves and congruence lifting in an upper triangular group and tests the quotient by finite support on periodic binary sequences. The third checks adjoint blocks, nonsemisimple centralizers, a finite prime-to-characteristic obstruction and congruence lifts. The fourth checks Smith exponents, a small trace table and the kernel bound on finite modules. The fifth compares spectra and conjugation ranks and tests the extra projective coordinate and measure examples. These programs do not certify the geometric inputs or the theorems.
