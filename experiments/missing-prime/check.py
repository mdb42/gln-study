"""Offline numerical experiment with the first odd level-one Maass form.

See README.md for the data source and derivation.
Only the Python standard library is needed. The input is read as text.
"""
import argparse
import hashlib
import json
import math
import re
from decimal import Decimal, localcontext
from functools import lru_cache
from pathlib import Path

SOURCE = "https://www2.math.uu.se/~astrombe/emaass/psl2z/coeff9"
SHA256 = "34036b8ae0a41bc5e1416adcb3841cd4be8bc0058d32c8e8a60d9bba24cff5a0"
LIMIT = 455
POINTS = tuple(complex(x, y) for x in (.11, .23, .37, .43)
               for y in (.45, .65, .85, 1.15))
CUTOFFS = (4, 8, 16, 32, 64)


def read_table(path):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Unexpected coeff9 file. Check its source and bytes.")
    text = raw.decode("ascii")
    r = float(re.search(r"R=([0-9.]+);", text)[1])
    entries = re.findall(r"C\[(\d+)\]\s*=\s*([+-]?\d+\.\d+);", text)
    if ([int(i) for i, _ in entries] != list(range(1, LIMIT + 1))
            or "symmetryclass=1;" not in text):
        raise ValueError("Expected the odd form with 455 coefficients.")
    return r, {int(i): Decimal(v) for i, v in entries}


def factor(n):
    return next((p for p in range(2, math.isqrt(n) + 1) if n % p == 0), n)


def expand(primes, limit, odd_only=False):
    c = {1: Decimal(1)}
    for n in range(3 if odd_only else 2, limit + 1, 2 if odd_only else 1):
        p = factor(n)
        if p == n:
            c[n] = primes[n]
        else:
            c[n] = c[p] * c[n // p]
            if n % (p * p) == 0:
                c[n] -= c[n // (p * p)]
    return c


def check_products(c):
    """All unordered Hecke products with m*n in the table, excluding m=1."""
    count = 0
    for m in range(2, math.isqrt(LIMIT) + 1):
        for n in range(m, LIMIT // m + 1):
            rhs = sum(c[m * n // (d * d)] for d in range(1, m + 1)
                      if m % d == n % d == 0)
            if abs(c[m] * c[n] - rhs) > Decimal("1e-60"):
                raise ArithmeticError(f"Hecke product failed at {m}, {n}")
            count += 1
    return count


@lru_cache(maxsize=None)
def nodes(theta, steps):
    # Trapezoidal rule on [0, 6], exploiting the even real part.
    return [(j / steps, math.cos(theta) * math.cosh(j / steps),
             math.sin(theta) * math.sinh(j / steps),
             .5 if j in (0, 6 * steps) else 1.)
            for j in range(6 * steps + 1)]


@lru_cache(maxsize=16384)
def kernel(r, s, theta=1.2, steps=64):
    """exp(pi*r/2) K_{i*r}(s). The contour shift reduces cancellation."""
    total = math.fsum(w * math.exp(-s * a) * math.cos(r * t - s * b)
                      for t, a, b, w in nodes(theta, steps))
    return math.exp((math.pi / 2 - theta) * r) * total / steps


def basis(r, n, z, theta=1.2, steps=64):
    return (math.sqrt(z.imag) * math.sin(math.tau * n * z.real)
            * kernel(r, math.tau * n * z.imag, theta, steps))


def recover_two(r, odd_primes, limit, theta=1.2, steps=64):
    # At x=1/8 and x'=-3/8 all terms with 4|n vanish. For n=2m
    # with m odd, c[n] = c[2]*c[m], so the residual is A+B*c[2].
    c = expand(odd_primes, limit, odd_only=True)
    y = math.sqrt(1 / 3 - 1 / 64)
    z, w = complex(1 / 8, y), complex(-3 / 8, 3 * y)

    def term(n, coefficient):
        return float(coefficient) * (basis(r, n, z, theta, steps)
                                     - basis(r, n, w, theta, steps))

    a = math.fsum(term(n, c[n]) for n in range(1, limit + 1, 2))
    b = math.fsum(term(n, c[n // 2]) for n in range(2, limit + 1, 4))
    if abs(b) < 1e-3:
        raise ArithmeticError("Ill-conditioned recovery")
    return -a / b, b


def wave(r, c, z, limit):
    return math.fsum(float(c[n]) * basis(r, n, z) for n in range(1, limit + 1))


def residual(r, c, limit):
    return max(abs(wave(r, c, z, limit) - wave(r, c, -1 / z, limit)) for z in POINTS)


def run(path):
    r, table = read_table(path)
    with localcontext() as ctx:
        ctx.prec = 70
        odd = {n: +table[n] for n in range(3, LIMIT + 1, 2) if factor(n) == n}
        # Supply no even entries, including c[2], until all predictions are made.
        estimates = [recover_two(r, odd, k) for k in CUTOFFS]
        direct, _ = recover_two(r, odd, 64, theta=0., steps=128)
        predicted, sensitivity = estimates[-1]
        primes = {**odd, 2: +table[2]}
        ctx.prec = 90
        original = expand(primes, LIMIT)
        flipped = expand({**odd, 2: -primes[2]}, LIMIT)
        error = max(abs(original[n] - table[n]) for n in range(2, LIMIT + 1)
                    if n not in primes)
        checks = [check_products(c) for c in (original, flipped)]
        if checks != [983, 983] or len(primes) != 87:
            raise ArithmeticError("Unexpected coverage")
    reference = float(table[2])
    rows = []
    for k, (estimate, _) in zip(CUTOFFS, estimates):
        with localcontext() as ctx:
            ctx.prec = 90
            recovered = expand({**odd, 2: Decimal(str(estimate))}, k)
        rows.append(dict(harmonics=k, estimate=estimate,
                         published_max_gap=residual(r, original, k),
                         recovered_max_gap=residual(r, recovered, k),
                         flipped_max_gap=residual(r, flipped, k)))
    last = rows[-1]
    if (error >= Decimal("1e-60") or abs(predicted - reference) >= 1e-10
            or abs(direct - predicted) >= 1e-8 or last["published_max_gap"] >= 1e-9
            or last["recovered_max_gap"] >= 1e-9 or last["flipped_max_gap"] < 1e-2):
        raise ArithmeticError("Numerical consistency or discrimination check failed")
    return dict(source=SOURCE, sha256=SHA256, r=r, entries=LIMIT, primes=len(primes),
                composites=LIMIT - 1 - len(primes), prime_digits=70,
                max_composite_error=f"{error:.4E}", hecke_products_each=checks[0],
                published_c2=reference, estimated_c2=predicted, inversion_slope=sensitivity,
                unshifted_estimate=direct, test_points=[[z.real, z.imag] for z in POINTS],
                convergence=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coeff9", type=Path, help="local data file, see README.md")
    print(json.dumps(run(parser.parse_args().coeff9), indent=2, allow_nan=False))
