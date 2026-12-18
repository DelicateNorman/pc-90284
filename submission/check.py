"""Algebra checks for perpendicular lenses. No floating arithmetic."""

import sympy as S


def zero(expr):
    v = S.factor(expr)
    assert v == 0, v


a, b, A, H, m, n = S.symbols("a b A H m n")
C = 1 - A
c, D = A + H * C, A * H + C
s = a + b
d = a - b
p = a * b
X = (A * (1 - b) ** 2 - m * d / 2) / d**2
Y = (m * d / 2 - A * (1 - a) ** 2) / d**2
U = X + Y
W = (U - A) ** 2 + 4 * A * Y
zero(1 - m * (U - A) / W - a)
zero(1 - m * (U + A) / W - b)
V = (a * a * X + b * b * Y) / H
zero(H * V - C * (2 * p - H * s) / d - s / d * (c - 2 * p / s - m * d / 2))
# Rebuild the second lens components, imposing only (5).
mm = 2 * (c - 2 * p / s) / d
nn = 2 * (D * p / H - 2 * p / s) / d
W2 = (V - C) ** 2 + 4 * C * a * a * X / H
for j, Sgn in [(a, 1), (b, -1)]:
    zero((W2 * (1 - H / j) - nn * (V + Sgn * C)).subs(m, mm))
zero((X * d**2).subs(m, mm) - (C * (2 * p / s - H) - A * b * b * (2 / s - 1)))
zero((Y * d**2).subs(m, mm) - (A * a * a * (2 / s - 1) - C * (2 * p / s - H)))
print("Both lenses, weighted moment and component signs verified")

r, g, t = S.symbols("r g t", positive=True)
k = 1 - r**2
P0 = S.Symbol("P0")
# Chain rule for 2p/s, p'=g, s'=(d+2g)/s
ds = (d + 2 * g) / s
df = m / 2 + 2 * g / s - 2 * p * ds / s**2
zero((d * df).subs({g: (p - P0) / d, m: mm}) - c + (p + P0) * (s * s + d * d) / s**3)
bracket = 1 - (1 + r * r) * (k / (k + m * r) + k / (k + n * r)) / 2
zero(
    2 * (k + m * r) * (k + n * r) * bracket
    - r * k * k * (m + n + 2 * m * n * r / k**2 - 2 * r)
)
zero(c * D - H - A * C * (1 - H) ** 2)
zero((k + m * r) * (k + n * r) / k - 1 - (r * (m + n) - r**2 + m * n * r**2 / k))
print("Chain rule, slope and product identities verified")

h = r * (1 - r) ** 2 / ((1 + r) * (1 + r - r * r))
bound = h / (1 + h) ** 2
j = (2 * r - 1) * k**2 / (2 * r)
cut = S.Rational(2, 3)
for i, e in enumerate(
    [
        S.Rational(12, 5) - j / bound,
        4 - j / bound,
        S.Rational(12, 5) * r * r * (1 + r * r) - 4 * k * k,
        S.Rational(4, 9) - r * r - bound * (4 - 3 * r * r * (1 + r * r) / k**2),
    ]
):
    lo, hi = (S.Rational(1, 2), cut) if i == 0 else (cut, 1)
    num, den = S.cancel(e.subs(r, (lo + hi * t) / (1 + t))).as_numer_denom()
    assert all(c > 0 for c in S.Poly(den, t).all_coeffs())
    assert all(c > 0 for c in S.Poly(num, t).all_coeffs())
    assert not i == 0 or e.subs(r, hi) > 0
    print(i + 1, S.Poly(num, t).primitive()[1].all_coeffs())
