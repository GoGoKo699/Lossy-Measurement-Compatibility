# How weak can the requested measurements be?

**For all finite POVMs, the optimal common detector efficiency is asymptotic to d(1−p)^(d−1) uniformly from p=(1+ε)ln(d)/d up to 1/2 for every fixed ε>0.**

Fix ε > 0. A single parent is required to simulate each requested measurement using classical postprocessing as in the [compatibility model](compatibility.md). Visibility p and efficiency η are common to all requests in dimension d. The visibility can now vanish with d. The asymptotic is relative and uniform over the stated interval for all sufficiently large d. The argument uses a continuous Haar parent. It makes no uniform finite-parent size claim.

Put A = (1−p)^(d−1). The [averaged basis witness](compatibility.md) still gives η ≤ dA, since its upper bound uses a sum of positive parts regardless of cap intersections. Below visibility one half even basis caps can overlap. We must control this in addition to the nearby effects of a nonorthogonal measurement.

## Separate nearby competitors from the many distant ones

Use a rank-one refinement tᵢPᵢ with Σᵢ tᵢPᵢ = I, and cap Cᵢ where the squared overlap with axis aᵢ exceeds p. As before put L = Σⱼ tⱼ 1(Cⱼ) and B = 1−1/max(1,L). Fix i, take zⱼ = |⟨aᵢ,aⱼ⟩|² and average conditionally on Cᵢ. Since 0 ≤ B ≤ 1 and Σⱼ tⱼzⱼ = 1,

> Eᵢ B² ≤ Eᵢ B ≤ Σⱼ tⱼ(1−zⱼ) Pr(Cⱼ | Cᵢ).

Choose a small fixed cutoff z₀ > 0 specified below. At zⱼ ≥ z₀ the weights sum to at most 1/z₀. The [conditional cap argument](cap-bounds.md) gives probability at most 2 exp(−c dp(1−zⱼ)) for an absolute c > 0 and d sufficiently large. Its two elementary exponents are proportional to (d−1)p/(1−p) and (d−2)p. Thus this part costs O(1/(z₀dp)).

For zⱼ < z₀ sharpen the exponent. Write U for squared overlap with aᵢ. Conditional on Cᵢ the probability U > 4p is at most exp(−3(d−1)p), zero when 4p ≥ 1. Otherwise, on U ≤ 4p, the component along aᵢ contributes at most 2√(z₀p) to the amplitude on aⱼ. The independent Haar direction in the perpendicular space must then have squared overlap with a specified unit vector at least p(1−2√z₀)². The radial multiplier and the projection length are at most one. Consequently

> Pr(Cⱼ | Cᵢ) ≤ exp(−3(d−1)p) + exp(−(d−2)p(1−2√z₀)²).

Take z₀ below 1/4 so small that (1+ε)(1−2√z₀)² > 1. Even after multiplication by the total frame weight d this contribution vanishes. Hence the conditional second norm of B tends uniformly to zero.

## Maintain all operator moments

The [quadratic form argument](cap-bounds.md) needs a bound independent of the vanishing p. For W = ⟨x,Hx⟩ the decomposition there has mutually orthogonal affine, linear and traceless quadratic parts. The affine fourth-to-second norm bound is uniform by centering the beta variable. The traceless quadratic part has the same property since 1−p ≥ 1/2. For the linear term its independent radial multiplier squared is 4U(1−U), with mean at least 4p(1−p)(d−1)/d. Its fourth moment is at most 16 Eᵢ U² = O(p²), since U has the conditional law p+(1−p)V with E V² = 2/(d(d+1)). This proves the needed uniform fourth-to-second norm comparison for the linear part too. Interpolation gives

> ‖W‖₂ ≤ C Eᵢ|W|.

For each label reserve tᵢ 1(Cᵢ)(1−B) of the parent response. Those amounts sum to at most one. Whenever EᵢW ≥ 0, Cauchy–Schwarz gives Eᵢ[(1−B)W₊] ≥ (1−o(1))EᵢW, uniformly in H, using Eᵢ|W| ≤ 2EᵢW₊. For a negative mean the inequality is automatic. By [convex separation](compatibility.md) each label can therefore use part of its reservation to realize exactly the conditional cap moment pPᵢ+(1−p)I/d scaled by a common factor 1−o(1). The unused mass yields no click. Multiplication by dA proves the lower bound. This argument leaves the critical window dp = ln d + O(1) open.

## A reproducible check

Integrate the intersection of two orthogonal complex caps by the simplex density in dimension six at visibility one fifth. The conditional collision probability is positive. Run `python3 verification/check_weak_visibility.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_weak_visibility.py)
