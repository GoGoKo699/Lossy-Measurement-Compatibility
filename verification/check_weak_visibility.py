"""How weak can the requested measurements be?"""
from fractions import Fraction as F
from math import comb

p = F(1, 5)
d = 6
# Conditional integration over the first complex-simplex coordinate.
# After conditioning on U=u, a second coordinate is (1-u)*Beta(1,d-2).
start = 1-2*p
joint = F(0)
for k in range(d-1):
    joint += (d-1)*comb(d-2, k)*(-1)**k*start**(d-2-k)*start**(k+1)/(k+1)
conditional = joint/(1-p)**(d-1)
print("Conditional intersection", conditional)
assert conditional == F(3, 4)**5
print("OK")
