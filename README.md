# The adelic Mumford–Tate image and the Hodge-maximal cover

**Conditional research note · 29 December 2026 · Independent review pending**

[Paper, 9 pages](main.pdf) · [LaTeX](main.tex) · [中文证明](proof-zh.md) · [Frobenius proof](frobenius.md) · [Sources and prior work](sources.md) · [Finite checks](check_quotient.py)

**Prior work correction.** OpenAI’s [Theorem J](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/J/Spec.lean#L79-L104) already states a stronger exact image description over number fields, including the Hodge-maximality criterion. The initial search missed this declaration. The [source map](sources.md) gives its scope and explains the separate issue of prescribed embeddings over finitely generated fields. The proof here gives a different conditional route.

For a fixed variety, a bound on each local Galois index leaves open the possibility of a missing coset at infinitely many primes. This note computes those cosets under two explicit inputs. The resulting criterion applies to Serre’s [adelic Mumford–Tate conjecture](https://arxiv.org/pdf/1508.06426#page=5) and to [Lin’s Conjecture 5.2.8](https://arxiv.org/pdf/2510.10403#page=23) when Hodge maximality fails.

### Main result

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

The note proves an implication with the hypotheses stated on page 2. The cited recent proofs and their formal-to-geometric interpretation have not been independently certified here. The adelic result itself has no Lean verification in this repository. No priority claim is made. The draft and checks were developed with AI assistance.

### Reproduce

Run the following from the repository root with Python 3.9 or newer and a standard TeX Live installation.

~~~sh
python3 check_quotient.py
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The Python program checks examples of the integral quotient calculation using independent finite presentations. It does not certify the geometric inputs or the theorem.
