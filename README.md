# A common detector for noisy, lossy measurements

**If the measurement is chosen only after the detector has fired, how efficient can
a single detector be for every quantum measurement in high dimension?**

At fixed visibility $`1/2\lt p\lt 1`$, allowing arbitrary finite-outcome quantum measurements
changes the known projective efficiency threshold by at most a vanishing relative fraction.
A finite parent measurement suffices. Its output is decoded classically after the measurement
choice arrives.

For dimension $`d`$ and sufficiently large $`d`$, the optimal common efficiency satisfies

```math
1-\frac{C_p}{d}\le
\frac{\eta_*(p,d)}{d(1-p)^{d-1}}\le1.
```

The denominator is [Sekatski's exact threshold](https://arxiv.org/abs/2304.08548) for
projective measurements. Whether generalized measurements attain that value exactly
at finite dimension remains open here.

## How the result works

For an orthonormal basis, a parent result can fall in at most one cap around the requested
directions. For a general measurement several caps can overlap. The proof bounds the
resulting competition for probability and repairs every operator moment exactly. It
also bounds the outcome count $`M`$ of a finite parent on a logarithmic scale.

```math
\log_2 M=(d-1)\log_2\frac1{1-p}+O_p(\log d).
```

A covering argument gives the same leading term for any positive efficiency.

## How weak can the requested measurements be?

For all finite POVMs, the optimal common detector efficiency is asymptotic to d(1−p)^(d−1) uniformly from p=(1+ε)ln(d)/d up to 1/2 for every fixed ε>0.

[Derivation](science/weak-visibility.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_weak_visibility.py)

## Reading routes

- [Scientific overview](science/README.md) and [principal result](science/compatibility.md)
- [Finite outcome count](science/finite-parent.md)
- [Learning map](learning/README.md) and [worked example](learning/bridge.md)
- [Earlier work](references/README.md) and [bibliography](references/bibliography.md)
- [Question index](llms.txt)

## Reproduce the checks

Only the Python standard library is required.

```bash
python3 verification/check.py
```

The script integrates cap moments with rational arithmetic and tests an overlap that
makes the uncorrected response impossible. See the [verification guide](verification/README.md)
for the expected results and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
