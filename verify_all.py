import random
from fractions import Fraction
rng = random.Random(20169)
for _ in range(5000):
    Dose = Fraction(rng.randint(500, 4000), 1); CL = Fraction(rng.randint(1, 20), 2)
    MIC = Fraction(rng.randint(1, 16), 4); T = Fraction(rng.randint(100, 600), 1)
    assert (T < (Dose / CL) / MIC) == (T * CL * MIC < Dose)
    r = Fraction(rng.randint(1, 20), 100); d1 = Fraction(rng.randint(1, 7), 1); d0 = d1 + Fraction(rng.randint(1, 10), 1)
    assert r * d0 - r * d1 == r * (d0 - d1) > 0
assert 400 < (Fraction(2000, 4) / 1) and 400 * 4 * 1 < 2000
print("HLTH-20169 VERIFY_ALL_PASS (5000 trials)")
