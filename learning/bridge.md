# From measurement effects to a collision between labels

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/),
Cambridge University Press, 2018. Section numbers and page numbers below follow the
author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

## Where to start

- [§1.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) (p. 35) introduces convex
  sets and separation, used for the available conditional moments.
- [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (p. 100) gives the positive-effect
  description of a measurement.
- [§7.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (p. 408) provides uniform
  spherical measure and Haar measure for the parent and the basis samples.

## From the textbook to the experiment

A measurement is an indexed family of positive operators summing to the identity. Here
the desired effect for label $`i`$ is $`\eta(pE_i+(1-p)\mathrm{Tr}(E_i)I/d)`$. The parent
has operator density $`d|x\rangle\langle x|`$ under uniform complex rays. A classical
label assignment integrates this density against a probability between zero and one.
Separation tests whether all the desired real linear functionals of an operator can
hold simultaneously. The [cap estimates](../science/cap-bounds.md) quantify how much
of the density must be reserved for competing labels.

## Worked example

Take three real qubit rays forming a trine on the Bloch sphere. Each effect has weight
$`2/3`$ and any two rays have squared overlap $`1/4`$. Choosing phases to make their
inner product positive, the normalized sum of two rays has squared overlap $`3/4`$ with
each. At $`p=3/5`$ the two uncorrected cap responses would add to $`4/3`$. Thus a pointwise
allocation can fail even though each individual cap has the desired mean. [The repair](../science/compatibility.md)
restores the target operators after a common efficiency reduction at large dimension.

[Learning map](README.md) · [Full argument](../science/compatibility.md) · [Earlier work](../references/README.md)
