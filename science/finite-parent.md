# The number of parent outcomes

At any fixed $`1/2\lt p\lt 1`$, the [common measurement](compatibility.md) can be chosen
finite. For sufficiently large $`d`$ it reaches efficiency at least $`(1-C_p/d)d(1-p)^{d-1}`$
with

```math
\log_2 M=(d-1)\log_2\frac1{1-p}+O_p(\log d)
```

outcomes counted on a logarithmic scale. The leading term is necessary even at arbitrarily
small positive efficiency.

## A finite parent

Choose $`B_0=\lceil d^{18}/A\rceil`$ independent Haar bases and use their uniform mixture,
storing both the basis and its outcome. The empirical distribution $`\widehat\nu`$ giving
each vector mass $`1/(dB_0)`$ has exact first moment $`I/d`$. With positive probability
it approximates the following Haar integrals to additive error $`O_p(A/d^6)`$ simultaneously
for all cap centers and Hermitian $`H`$ of operator norm one.

* Single caps and intersections of two caps.
* Cap indicators multiplied by $`W_+`$ or $`W^2`$, with $`W(x)=\langle x|H|x\rangle`$.

To see this, take $`d^{-10}`$ nets for unit centers and for the unit sphere of Hermitian
matrices in operator norm. Volumetric packing gives logarithmic cardinalities $`O(d^2\log d)`$
for all needed tuples. Bracket each cap at its net center with thresholds $`p\pm 3d^{-10}`$.
The bracket mass difference is $`O_p(A d^{-9})`$ by the exact cap area. A change of
$`H`$ at net scale changes the multipliers by at most $`2d^{-10}`$. For any net test
with either bracket, one independent sample is its average over a basis. That average
lies in $`[0,1]`$ and has expectation and variance at most $`2A`$ for large $`d`$. Bernstein's
inequality bounds the failure probability at error $`A/d^6`$ by $`2\exp[-c B_0 A/d^{12}]`$.
A union bound succeeds. Bracketing, including the empirical mass of the enclosing cap
when changing the multiplier, extends the estimates off the nets.

For clarity, scale empirical integrals over $`C_i`$ by $`1/A`$ and denote them by $`\widehat{\mathbb E}_i`$.
They need not have mass exactly one. In the [collision estimate](cap-bounds.md), each
square root of a conditional intersection probability increases by at most $`O_p(d^{-3})`$.
The total weights sum to $`d`$, so the empirical second norm of $`B`$ remains $`O_p(1/d)`$.
The empirical second norm of $`W`$ is at most its Haar conditional norm plus $`O_p(d^{-3})`$.
Thus

```math
\begin{aligned}
&\widehat{\mathbb E}_i[(1-B)W_+]\\
&\ge\mathbb E_i W_+ - O_p(d^{-6})\\
&\quad-O_p(d^{-1})\big(\|W\|_{2,i}+O_p(d^{-3})\big).
\end{aligned}
```

Here $`O_p`$ denotes a bound with constants depending on visibility. If $`\mathbb E_i W\ge0`$,
the Haar positive-part average is at least $`c_p\|W\|_{2,i}\ge c'_p/d`$. All errors
are absorbed into the relative $`O_p(1/d)`$ loss. Negative means are automatic. The
same separation argument therefore implements the **exact Haar targets** with a finite
parent. For each specified POVM, finding response probabilities amounts to solving a
finite linear feasibility problem with the stated upper limits. The proof bounds the
outcome count, with no efficient uniform compilation claim.

## A covering obstruction

Refine any $`M`$ parent effects spectrally into at most $`dM`$ rays. To simulate the
noisy click for a requested unit projector, its trace-normalized effect must be a convex
combination of these rays. One ray must have squared overlap at least $`p+(1-p)/d`$
with that requested direction. These caps cover the sphere, each having measure $`[(1-p)(1-1/d)]^{d-1}`$.
The union bound gives the lower bound on $`\log_2 M`$.

[The efficiency theorem](compatibility.md) · [Context](../references/related-work.md)
