"""Check the cap law and collision mechanism. Python 3, standard library only."""
from fractions import Fraction as F
from math import comb
from random import Random


def monomial(k, p, d):
    # Integrate u^k (d-1)(1-u)^(d-2) directly from p to one.
    return sum((d-1)*comb(d-2,j)*(-1)**j * (1-p**(j+k+1))/(j+k+1)
               for j in range(d-1))


for d in (2, 3, 7, 17, 41):
    p = F(3,5)
    area = monomial(0,p,d)
    click = monomial(1,p,d)
    assert area == (1-p)**(d-1)
    assert click/area == p+(1-p)/d
    assert d*d*(click-p*area) == d*area*(1-p)
    if d>2:
        assert click/area != p+(1-p)/(d-1)

# Trine states have two axes at squared overlap 1/4. The normalized
# bisector has overlap 3/4 with each. The naive response exceeds one.
assert F(3,4)>p and 2*F(2,3)>1

# Near-coincident rays with z=1-1/d can both have weight 1/(1+sqrt(z)).
# Their sum is completed to a POVM by the positive complement. Estimate
# the clipping due to this pair alone by conditional sampling, not rare events.
from math import sqrt, cos, pi
rng = Random(913)
for d in (16,64,256):
    z = 1-1/d
    w = 1/(1+sqrt(z))
    b = 1-1/(2*w)
    collisions = 0
    for _ in range(10000):
        u = 1-.4*rng.random()**(1/(d-1))
        v2 = 1-rng.random()**(1/(d-2))
        a = sqrt(z*u)
        t = sqrt((1-z)*(1-u)*v2)
        collisions += (a*a+t*t+2*a*t*cos(2*pi*rng.random()) >= .6)
    assert 0<collisions<10000 and 0<d*b<.3
    print("dimension",d,"conditional collisions",collisions,"scaled clipping",round(d*b,5))
print("exact cap moments and trine collision checked")
