"""Different check: directly eliminate a coordinate in the full lens equation."""

import sympy as S

t, h = S.symbols("t h", real=True)
I = S.I


def count(l, m=4, n=4):
    # Original first poles +/-1, second +/- i*l.
    beta = 1 - l**2
    z = h - t + I * t
    zb = h - t - I * t
    D = z**2 - 1
    Db = zb**2 - 1
    E = zb * D - m * z
    F = S.expand(
        (beta * z * Db - m * zb) * (E**2 + l**2 * D**2) - l**2 * n * E * D * Db
    )
    a, b = map(S.expand, F.as_real_imag())
    f = S.Poly(S.resultant(a, b, t), h)
    assert f.degree() == 33 and f.sqf_part().degree() == 33
    return f.count_roots(-S.oo, S.oo)


if __name__ == "__main__":
    for l, expected in [
        (S.Rational(1, 10), 25),
        (S.Rational(1, 2), 25),
        (S.Rational(2, 3), 17),
    ]:
        number = count(l)
        assert expected == number
        print("l =", l, "degree 33, squarefree, physical count =", number)
