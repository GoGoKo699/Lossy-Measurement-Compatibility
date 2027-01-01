# A common detector for noisy, lossy measurements

A parent is chosen once, before a requested measurement is known. Losers of the efficiency
lottery are explicitly recorded as no-click events. The question is whether a detector
optimized for all bases can handle all finite-outcome positive operator-valued measures
with nearly the same efficiency.

## Proof route

1. [The common detector](compatibility.md) — Define the loss model, prove the efficiency
   ceiling and turn a response bound into exact matrix identities.
2. [Cap estimates](cap-bounds.md) — Bound collisions and control the sign of every Hermitian
   test under conditional Haar measure.
3. [Finite outcome count](finite-parent.md) — Sample whole bases for exact normalization
   and prove the covering lower bound.

## Scope

Visibility is fixed strictly between one half and one. The constants may depend on visibility.
The construction offers an existence and outcome-count bound. It does not establish
the optimal finite-dimensional efficiency or an efficient universal algorithm.

[Worked example](../learning/bridge.md) · [Earlier work](../references/README.md) ·
[Finite checks](../verification/README.md) · [Overview](../README.md)

## [How weak can the requested measurements be?](weak-visibility.md)

For all finite POVMs, the optimal common detector efficiency is asymptotic to d(1−p)^(d−1) uniformly from p=(1+ε)ln(d)/d up to 1/2 for every fixed ε>0.
