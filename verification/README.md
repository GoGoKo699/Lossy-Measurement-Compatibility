# Checking the cap argument

Run the [check script](check.py) from the repository root. Only the Python standard
library is required. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

## Independent calculation

Expanding the squared-overlap density directly as a polynomial gives exact cap masses,
conditional means and projective scores at visibility 3/5 for dimensions 2, 3, 7, 17
and 41. The trine bisector gives a direct counterexample to adding responses without
a collision check. A conditional simulation then samples two close rays with squared
overlap 1−1/d and tests the size of the response removed for this pair.

## Expected output

```text
dimension 16 conditional collisions 3913 scaled clipping 0.25403
dimension 64 conditional collisions 3875 scaled clipping 0.25098
dimension 256 conditional collisions 3889 scaled clipping 0.25024
exact cap moments and trine collision checked
```

The conditional simulation has a fixed random seed. The final column is dimension times
the loss on a collision for these two rays. The simulation does not test all frames
or construct the exponentially large parent. The uniform estimates and support-function
argument supply those conclusions.

[Scientific overview](../science/README.md) · [Learning map](../learning/README.md)
· [Main page](../README.md)

## How weak can the requested measurements be?

From the project root run `python3 verification/check_weak_visibility.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/weak-visibility.md) explains the finite example and its limits.
