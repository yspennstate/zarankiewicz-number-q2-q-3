"""Checks the polynomial expansions displayed in the proof of Lemma 5, every entry of Table 1 (used in Lemma 6) and the
values used in Lemma 8, by exact integer arithmetic: 2 <= q <= 2000 for the expansions, q = 2..9 for the table."""
from fractions import Fraction as Fr


def B(x):
    return x * (x - 1) // 2


def J(n, F):
    d, s = divmod(F, n)
    return n * B(d) + d * s


for q in range(2, 2001):
    n, M = q * q + q - 3, q * q - 3 * q + 3
    L = n - M
    assert L == 4 * q - 6
    assert (2 * q - 3) * (q + 1) * M == 2 * q**4 - 7 * q**3 + 6 * q**2 + 6 * q - 9
    assert M * L == 4 * q**3 - 18 * q**2 + 30 * q - 18
    assert Fr(3 * B(M)) == Fr(3 * q**4 - 18 * q**3 + 42 * q**2 - 45 * q + 18, 2)
    assert Fr(n * B(q - 1)) == Fr(q**4 - 2 * q**3 - 4 * q**2 + 11 * q - 6, 2)
    assert (q - 2) * M == q**3 - 5 * q**2 + 9 * q - 6
    C = (2 * q - 3) * (q + 1) * M - M * L - 3 * B(M) - n * B(q - 1) + (q - 2) * M
    assert C == 2 * q - 3
    if q >= 10:
        t = M + 1
        assert divmod((q + 1) * t, n) == (q - 3, 7 * q - 5)
        assert J(n, (q + 1) * t) - B(t) == q - 9

table = {2: (1, 3, 2, 2, 0, 3, 1, 2), 3: (1, 9, 4, 1, 7, 7, 6, 1), 4: (1, 17, 8, 2, 6, 29, 28, 1),
         5: (2, 27, 15, 3, 9, 108, 105, 3), 6: (2, 39, 23, 4, 5, 254, 253, 1), 7: (3, 53, 34, 5, 7, 565, 561, 4),
         8: (4, 69, 47, 6, 9, 1089, 1081, 8), 9: (2, 87, 59, 6, 68, 1713, 1711, 2)}
for q, row in table.items():
    a = row[0]
    n, M = q * q + q - 3, q * q - 3 * q + 3
    t = M + a
    d, s = divmod((q + 1) * t, n)
    assert row == (a, n, t, d, s, J(n, (q + 1) * t), B(t), J(n, (q + 1) * t) - B(t)), q
rows = {q: r[0] for q, r in table.items()}
for q, a in rows.items():
    n, M = q * q + q - 3, q * q - 3 * q + 3
    t = M + a
    d, s = divmod((q + 1) * t, n)
    print(q, a, n, t, f"{n}*{d}+{s}", J(n, (q + 1) * t), B(t), J(n, (q + 1) * t) - B(t))
    assert 1 <= a <= (4 * q - 6) / 2 and J(n, (q + 1) * t) > B(t)
for q in (7, 8):
    n, M = q * q + q - 3, q * q - 3 * q + 3
    F = (q + 1) * M
    print(q, divmod(F, n), J(n, F), B(M), J(n, F + 1) - J(n, F))
    assert J(n, F) == B(M) - 3 and J(n, F + 1) > B(M)
print("all display checks passed")
# final step of the proof: B(N+1) < 2q-3 with the bound on N from Lemma 6, for every q >= 2
Nmax = lambda q: 0 if (q <= 4 or q >= 10) else {5: 1, 6: 1, 9: 1, 7: 2, 8: 3}[q]
for q in range(2, 2001):
    assert B(Nmax(q) + 1) < 2 * q - 3, q
print("final step checked for 2 <= q <= 2000")
