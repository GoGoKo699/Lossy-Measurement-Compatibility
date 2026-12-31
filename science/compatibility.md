# A common measurement for arbitrary noisy detectors

Fix a visibility $`1/2\lt p\lt 1`$ and write $`\delta=1-p`$. A finite-outcome POVM on
$`\mathbb C^d`$ has positive effects $`E_i`$ summing to the identity. Its noisy lossy
version has effects

```math
\eta\left(pE_i+\delta\frac{\mathrm{Tr}E_i}{d}I\right)
\quad\text{and}\quad (1-\eta)I
```

for the ordinary labels and the additional no-click label. Compatibility means that
one fixed parent measurement on the incoming system suffices. After learning which POVM
is requested, a classical random map of the stored outcome must reproduce its effects
exactly. All outcome counts are allowed. Define $`\eta_*(p,d)`$ as the supremum common
efficiency over parents for this entire family.

Put $`A=\delta^{d-1}`$. For sufficiently large $`d`$,

```math
(1-C_p/d)dA\le\eta_*(p,d)\le dA .
```

The upper bound is the [known sharp projective threshold](../references/related-work.md).
In particular the ratio to that threshold tends to one. The result leaves exact finite-dimensional
equality open. The lower bound can even use a [finite parent with $`A^{-1}`$ times polynomially many outcomes](finite-parent.md).

## Why the projective threshold is an upper bound

Refine any parent into rank-one effects $`d|x\rangle\langle x|\,d\nu(x)`$ for a probability
measure $`\nu`$. Test its classical decoding of a Haar-random orthonormal basis, scoring
label $`i`$ by the operator $`P_i-pI`$, where $`P_i`$ is the corresponding projector.
The sum of traces against the target effects is $`\eta\delta`$. For each parent result,
the conditional score is at most the sum of the positive parts of $`\langle x|P_i|x\rangle-p`$.
Averaging the basis gives an upper bound $`d^2\mathbb E(U-p)_+=d\delta^d`$, as $`U`$
has tail $`(1-u)^{d-1}`$ on $`[0,1]`$. One can first take the pointwise upper bound
for each basis and only then integrate, without requiring measurable choices of decoders
across bases. This proves $`\eta\le d A`$.

## The collision problem

Use Haar probability $`\nu`$ as the parent measure. Spectrally refine any requested
POVM into $`t_i P_i`$ with $`P_i=|a_i\rangle\langle a_i|`$ rank one, $`t_i\gt 0`$, $`\sum_i t_i P_i=I`$.
Coarsening restores the original labels. The cap $`C_i=\{x:|\langle a_i,x\rangle|^2\ge p\}`$
has measure $`A`$ and conditional mean projector

```math
R_i=pP_i+\delta I/d.
```

Indeed the conditional mean squared overlap is $`p+\delta/d`$, and all perpendicular
directions are equivalent. For basis measurements the caps are disjoint and these identities
attain $`dA`$. For general POVMs the putative responses $`t_i\mathbf1_{C_i}`$ may sum
to more than one.

Write $`L=\sum_j t_j\mathbf1_{C_j}`$ and $`B=1-1/\max(1,L)`$. Reserve for label $`i`$
up to $`t_i\mathbf1_{C_i}(1-B)`$ of each parent outcome. These upper limits sum to at
most one. Two [uniform estimates](cap-bounds.md) hold conditionally on $`C_i`$, with
$`\mathbb E_i`$ denoting the conditional average. For every Hermitian $`H`$, put $`W(x)=\langle x|H|x\rangle`$.
Then

```math
\|B\|_{2,i}\le C_p/d,\qquad
\|W\|_{2,i}\le C_p\mathbb E_i|W|.
```

## Repairing every matrix element

The compact convex set of available conditional moments for label $`i`$ consists of

```math
\mathbb E_i[h(x)|x\rangle\langle x|],\qquad 0\le h\le1-B.
```

Compactness follows from weak-star compactness of this bounded interval of functions
and continuity of the finitely many moments. Its support function in direction $`H`$
is $`\mathbb E_i[(1-B)W_+]`$. For $`\mathbb E_i W\ge0`$,

```math
\begin{aligned}
&\mathbb E_i[(1-B)W_+]\\
&\ge \mathbb E_i W_+-\|B\|_{2,i}\|W\|_{2,i}\\
&\ge (1-C'_p/d)\mathbb E_i W_+ .
\end{aligned}
```

The last step uses $`\mathbb E_i|W|\le2\mathbb E_i W_+`$. If $`\mathbb E_i W\lt 0`$,
a nonnegative support function already exceeds the desired scaled mean. Separation therefore
puts $`(1-C'_p/d)R_i`$ in the available set for every $`i`$, with the same constant.
Use the witnessing $`h_i`$ to assign response $`t_i\mathbf1_{C_i}h_i`$, and the remaining
probability to no click. This implements the target matrix identities exactly. Merely
dividing responses by $`\max(1,L)`$ could distort both the visibility and the axes.

[Cap estimates](cap-bounds.md) · [Finite parent](finite-parent.md) · [Checks](../verification/check.py)
