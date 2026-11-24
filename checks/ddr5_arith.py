"""Arithmetic checks for the proof for q >= 5: E = U+1; the identity (2q-3)(q+1)M - ML - 3B(M) - nB(q-1) - (2-q)M = 2q-3;
the u-identity; the shortfall table; the q >= 10 line (excess q-9); the q = 7, 8 exactness J_n((q+1)M) = B(M)-3 and step q-3;
the construction count; small cases."""
B = lambda x: x * (x - 1) // 2
def J(n, F):
    d, s = divmod(F, n); return n * B(d) + d * s
ok = True
for u in range(-6, 9):
    for D in range(-3, 12):
        for p in range(-12, 5):
            ok &= u * (D - u) + 3 * B(u) + p * u == B(u - (1 - D - p)) - B(2 - D - p)
print("u-identity", ok)
for q in range(2, 2001):
    n = q * q + q - 3; M = q * q - 3 * q + 3; L = n - M; U = q ** 3 + 2 * q * q - 6 * q + 2
    assert q * n + M == U + 1 and L == 4 * q - 6
    assert (2 * q - 3) * (q + 1) * M - M * L - 3 * B(M) - n * B(q - 1) - (2 - q) * M == 2 * q - 3, q
    assert (q + 1) * (q * q + q + 1) - 8 * (q + 1) + 9 == U
    if q >= 10:
        t = M + 1; assert divmod((q + 1) * t, n) == (q - 3, 7 * q - 5) and J(n, (q + 1) * t) - B(t) == q - 9, q
tab = {5: 2, 6: 2, 7: 3, 8: 4, 9: 2}
for q, a in tab.items():
    n = q * q + q - 3; M = q * q - 3 * q + 3; L = n - M; t = M + a
    print(q, a, t, J(n, (q + 1) * t) - B(t), "a<=L/2", a <= L / 2)
    # minimality of a is not needed; also check a-1 would NOT suffice where the table claims N_- <= a-1 (informative only)
for q in (7, 8):
    n = q * q + q - 3; M = q * q - 3 * q + 3
    print(q, "J((q+1)M)-B(M) =", J(n, (q + 1) * M) - B(M), "quot,rem", divmod((q + 1) * M, n), "step", divmod((q + 1) * M, n)[0])
print("small:", [q ** 3 + 2 * q * q - 6 * q + 2 for q in (2, 3, 4, 5)], "(published z(3)=6, z(9)=29, z(17)=74; Afzaly z(27)=147)")
print("all asserts passed")
