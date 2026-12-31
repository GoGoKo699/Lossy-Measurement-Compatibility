# Two estimates inside a cap

We use the notation of [the compatibility proof](compatibility.md). The constants may
depend on the fixed visibility. A bound for one cap must work uniformly over the target
measurement, including nearly coincident effects.

## Lost response

Let $`z_j=|\langle a_i,a_j\rangle|^2`$. The frame identity gives $`\sum_j t_j z_j=1`$
and $`\sum_j t_j=d`$. In particular

```math
0\le B\le (L-1)_+\le\sum_j t_j(1-z_j)\mathbf1_{C_j}.
```

We claim that $`\Pr(C_j\mid C_i)\le C\exp[-c_p d(1-z_j)]`$. Set $`s=1-z_j`$. Up to a
global phase a conditional vector is $`x=\sqrt U a_i+\sqrt{1-U}\,v`$, where $`v`$ is
an independent uniform unit vector in the orthogonal complement. The probability of
$`U\gt p+ps/4`$ is at most $`\exp[-(d-1)ps/(4\delta)]`$. On its complement the first
component along $`a_j`$ has modulus at most $`\sqrt{p(1+s/4)(1-s)}\le\sqrt p(1-3s/8)`$.
Reaching cap $`j`$ requires a specified squared overlap of $`v`$ at least $`9ps/64`$,
since the perpendicular contribution has factor at most $`\sqrt{s}`$. Its tail is at
most $`\exp[-(d-2)9ps/64]`$. Coincident axes satisfy the claim directly.

Use the triangle inequality in conditional $`L^2`$. For $`z_j\ge1/2`$ the total weights
are at most two, while $`(1-z_j)e^{-c_p d(1-z_j)/2}=O_p(1/d)`$. For $`z_j\lt 1/2`$
the weights sum to at most $`d`$ and the exponential is uniformly small. This proves
$`\|B\|_{2,i}=O_p(1/d)`$.

## Conditional quadratic forms

Set $`m=d-1`$ and $`Y=(1-U)/\delta`$. Its density is $`m y^{m-1}`$ on the unit interval.
Relative to $`a_i`$ decompose $`H`$ into top entry $`a`$, coupling $`b`$, and lower
block $`cI+T`$ with $`\mathrm{Tr}T=0`$. Then

```math
\begin{aligned}
W&=a+(c-a)\delta Y\\
&\quad+2\sqrt{(1-\delta Y)\delta Y}\,\Re\langle b,v\rangle\\
&\quad+\delta Y\langle v|T|v\rangle .
\end{aligned}
```

The affine, linear and traceless quadratic terms are mutually orthogonal in conditional
$`L^2`$. Each has fourth norm bounded by a fixed multiple of its second norm. Here are
details of the constants needed for uniformity.

* For the affine term split off the mean. The variance of $`Y`$ is $`m/[(m+1)^2(m+2)]`$.
  The fourth moment of $`1-Y`$ is $`24/[(m+1)(m+2)(m+3)(m+4)]`$, so centering gives the
  claimed bound.
* The real part of the linear form has second moment $`\|b\|^2/(2m)`$ and fourth moment
  at most $`2\|b\|^4/[m(m+1)]`$. Its radial multiplier is bounded and has mean square
  at least $`4p\delta\,m/(m+1)`$.
* The traceless quadratic form has second moment $`\mathrm{Tr}(T^2)/[m(m+1)]`$ and fourth
  moment $`\frac{3\mathrm{Tr}(T^2)^2+6\mathrm{Tr}(T^4)}{m(m+1)(m+2)(m+3)}`$. Here $`\mathrm{Tr}(T^2)^2`$
  denotes the square of the trace. These identities follow by diagonalizing $`T`$ and
  using the uniform-simplex law of squared complex amplitudes, whose monomial moments
  are $`(m-1)!\prod k_j!/(m-1+\sum k_j)!`$. That law follows by normalizing independent
  unit exponentials. The radial second moment $`\delta^2m/(m+2)`$ is bounded below for
  fixed $`p`$.

The triangle inequality and orthogonality give $`\|W\|_{4,i}\le C_p\|W\|_{2,i}`$. Interpolation
$`\|W\|_2^3\le\|W\|_1\|W\|_4^2`$ proves the required first-moment estimate.

For [finite sampling](finite-parent.md) we also use $`\|W\|_{2,i}\ge c_p/d`$ when $`\|H\|_{\rm op}=1`$.
The displayed second moments control $`\|b\|/\sqrt d`$ and $`\|T\|_{\rm op}/d`$. The
affine variance controls $`|a-c|/d`$ and its mean controls the common offset. Together
these bound $`\|H\|_{\rm op}`$ by $`C_p d\|W\|_{2,i}`$.

[Common measurement](compatibility.md)
