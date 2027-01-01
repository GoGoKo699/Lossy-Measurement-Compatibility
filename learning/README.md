# Learning map

Twelve background milestones connect operator effects, noisy detection, invariant measures
and convex separation. Eighteen further milestones resolve overlapping caps and reduce
the parent to finitely many outcomes.

The [textbook bridge](bridge.md) identifies the relevant sections of Watrous and works
through an example. Each entry names its earlier dependencies and the part of the proof
it helps explain.

## Background and preliminaries

### M01 · What is a measurement effect?

Connect positivity and a probability on each input state to a matrix bounded by the identity.

Prerequisites — None · [Textbook bridge](bridge.md)

### M02 · Why must effects sum to the identity?

Explain how normalization of every input distribution constrains all labels together.

Prerequisites — M01 · [Textbook bridge](bridge.md)

### M03 · What does white noise do to an effect?

Track the trace while its directional information contracts at visibility p.

Prerequisites — M01 · [The common detector](../science/compatibility.md)

### M04 · Where does lost probability go?

Distinguish a recorded no-click label from conditioning the data on a successful click.

Prerequisites — M02, M03 · [The common detector](../science/compatibility.md)

### M05 · What is a common parent?

Express a requested label as a classical random response to an earlier outcome.

Prerequisites — M02, M04 · [Textbook bridge](bridge.md)

### M06 · Why focus on rank-one effects?

Refine an arbitrary effect spectrally and explain why summing the resulting labels restores
the requested measurement.

Prerequisites — M03, M05 · [The common detector](../science/compatibility.md)

### M07 · How does a basis differ from a general frame?

Use weighted projectors summing to the identity to see why nonorthogonal outcomes can coexist.

Prerequisites — M06 · [The common detector](../science/compatibility.md)

### M08 · Why use uniformly distributed rays?

Relate unitary invariance to normalization of the parent operator density.

Prerequisites — M02 · [Textbook bridge](bridge.md)

### M09 · What determines a spherical cap?

Recognize squared overlap as the coordinate whose tail fixes cap area in complex dimension d.

Prerequisites — M08 · [Cap estimates](../science/cap-bounds.md)

### M10 · Which response maximizes a linear test?

Select the positive part when a real score is multiplied by a bounded nonnegative response.

Prerequisites — M05 · [The common detector](../science/compatibility.md)

### M11 · How can a family of scalar comparisons imply matrix equality?

Relate support functions to membership in a convex set of operator moments.

Prerequisites — M01, M10 · [Textbook bridge](bridge.md)

### M12 · What must a universal detector accomplish?

Combine the frame normalization, cap geometry and moment constraints into one delayed-choice experiment.

Prerequisites — M04, M07, M09, M11 · [The common detector](../science/compatibility.md)

## Narrative and innovation

### M13 · Why does the projective argument give a ceiling?

Average over bases and bound any decoded score by the sum of its positive contributions.

Prerequisites — M09, M10, M12 · [The common detector](../science/compatibility.md)

### M14 · How is the projective ceiling attained?

Integrate the directional and perpendicular components inside one cap and use disjointness.

Prerequisites — M09, M13 · [The common detector](../science/compatibility.md)

### M15 · Why cannot the same rule be applied independently to every effect?

Use a trine bisector to exhibit two assigned probabilities with sum exceeding one.

Prerequisites — M07, M14 · [Textbook bridge](bridge.md)

### M16 · What is the least local repair to normalization?

Read the clipping factor as an upper bound on how much of a parent outcome each label can safely claim.

Prerequisites — M15 · [The common detector](../science/compatibility.md)

### M17 · How does the frame control nearby rays?

Bound the total weights at squared overlap at least one half with the selected axis.

Prerequisites — M07, M16 · [Cap estimates](../science/cap-bounds.md)

### M18 · Why are collisions of distant rays rare?

Condition on one cap and separate the radial tail from a large perpendicular projection.

Prerequisites — M09, M17 · [Cap estimates](../science/cap-bounds.md)

### M19 · How large is the lost response in mean square?

Combine the close-ray weight bound and far-ray exponential decay without counting labels individually.

Prerequisites — M17, M18 · [Cap estimates](../science/cap-bounds.md)

### M20 · Which parts of a Hermitian test matter?

Resolve the test into a radial affine function, a linear coupling and a traceless quadratic term.

Prerequisites — M08, M11 · [Cap estimates](../science/cap-bounds.md)

### M21 · Why calculate fourth moments?

Use conditional orthogonality and moment estimates to prevent the test from concentrating on a tiny tail.

Prerequisites — M20 · [Cap estimates](../science/cap-bounds.md)

### M22 · How can the surviving probability reproduce exact effects?

Bound the clipped support function and separate the scaled target from any candidate obstruction.

Prerequisites — M10, M11, M19, M21 · [The common detector](../science/compatibility.md)

### M23 · Why is a common reduction essential?

Explain how individual moment solutions fit together using the reserved response limits
and one no-click label.

Prerequisites — M16, M22 · [The common detector](../science/compatibility.md)

### M24 · How can a finite sample normalize exactly?

Sample entire orthonormal bases so the average projector is fixed even before concentration.

Prerequisites — M08, M23 · [Finite outcome count](../science/finite-parent.md)

### M25 · Which averages must be approximated uniformly?

Identify the one-cap, two-cap and test-weighted integrals that suffice for the separation proof.

Prerequisites — M19, M22, M24 · [Finite outcome count](../science/finite-parent.md)

### M26 · How do nearby axes affect the sample estimates?

Use nested caps and finite nets to move from fixed tests to all directions and test operators.

Prerequisites — M09, M25 · [Finite outcome count](../science/finite-parent.md)

### M27 · Why can small sampling errors be absorbed?

Lower-bound the conditional norm of a unit operator and compare it to the empirical error scale.

Prerequisites — M21, M26 · [Finite outcome count](../science/finite-parent.md)

### M28 · How many outcomes suffice?

Read the probability of a rare cap and the polynomial sampling overhead from the concentration bound.

Prerequisites — M24, M27 · [Finite outcome count](../science/finite-parent.md)

### M29 · What forces an exponential number of labels?

Use trace normalization to find a parent ray near each requested direction and cover the entire sphere.

Prerequisites — M06, M09, M28 · [Finite outcome count](../science/finite-parent.md)

### M30 · What has been resolved about general measurements?

Combine the relative efficiency bound and finite outcome cost while separating the remaining
finite-dimensional question.

Prerequisites — M13, M23, M29 · [Earlier work](../references/related-work.md)

[Proof route](../science/README.md) · [Main page](../README.md)

## How weak can the requested measurements be?

Choose a direction and list the measurement vectors inside a cap centered on it. The frame identity constrains the total weight there. Use separate estimates when two caps nearly coincide and when their centers are far apart.

[Follow the argument](../science/weak-visibility.md) · [Check the example](../verification/check_weak_visibility.py)
