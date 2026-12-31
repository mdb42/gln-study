"""Compare period means and inversion on the level-one Eisenstein series E(z,2).

Python 3.11+, no packages, files or network needed. See README.md for the
normalization, an independent lattice check and the limits of the comparison.
"""
import json
from math import cos, exp, fsum, pi, tau

ZETA3 = 1.2020569031595942854
ZETA4 = pi**4 / 90
HEIGHTS = (0.45, 0.65, 0.85, 1.15)
POINTS = tuple(complex(x, y) for y in HEIGHTS for x in (0.11, 0.23, 0.37, 0.43))
CUTOFFS = (4, 8, 16, 32)
SAMPLES = 128
SIGMA = {n: fsum(1 / d**3 for d in range(1, n + 1) if n % d == 0)
         for n in range(1, max(CUTOFFS) + 1)}


def constant(y):
    return y**2 + pi * ZETA3 / (2 * ZETA4 * y)


def oscillation(z, limit):
    x, y = z.real, z.imag
    return (2 * pi**2 / ZETA4) * fsum(
        n * SIGMA[n] * exp(-tau * n * y) * (1 + 1 / (tau * n * y)) * cos(tau * n * x)
        for n in range(1, limit + 1)
    )


def lattice(z, radius):
    """Sum all nonzero lattice points in a square. Multiples contribute zeta(4)."""
    total = fsum(1 / abs(c * z + d)**4
                 for c in range(-radius, radius + 1)
                 for d in range(-radius, radius + 1) if c or d)
    y = z.imag
    tail = 2 * (1 + abs(z)**2)**2 / (ZETA4 * y**2 * radius**2)
    return y**2 * total / (2 * ZETA4), tail


def gaps(limit):
    full, stripped, errors = [], [], []
    for z in POINTS:
        w = -1 / z
        a, b = oscillation(z, limit), oscillation(w, limit)
        c, d = constant(z.imag), constant(w.imag)
        full.append(abs((a + c) - (b + d)))
        stripped.append(abs(a - b))
        # The signed difference of the stripped series should be d - c.
        # This compares two rearrangements, not two independent checks.
        errors.append(abs((a - b) - (d - c)))
    return dict(harmonics=limit, full_max_gap=max(full), stripped_max_gap=max(stripped),
                predicted_gap_max_error=max(errors))


def run():
    limit = max(CUTOFFS)
    if SAMPLES <= limit:
        raise ValueError("Need more samples than harmonics to avoid aliasing the mean")
    means = []
    for y in HEIGHTS:
        values = [oscillation(complex(j / SAMPLES, y), limit) for j in range(SAMPLES)]
        means.append(dict(height=y, full=fsum(v + constant(y) for v in values) / SAMPLES,
                          stripped=fsum(values) / SAMPLES, expected=constant(y)))
    convergence = [gaps(k) for k in CUTOFFS]
    z = complex(0.23, 0.65)
    fourier = constant(z.imag) + oscillation(z, limit)
    independent = []
    for radius in (16, 64, 256):
        value, bound = lattice(z, radius)
        independent.append(dict(radius=radius, value=value, tail_bound=bound,
                                difference=fourier - value))
    if any(abs(m["stripped"]) > 1e-12 or abs(m["full"] - m["expected"]) > 1e-12
           or m["full"] < 1 for m in means):
        raise ArithmeticError("Unexpected horizontal average")
    last = convergence[-1]
    if (last["full_max_gap"] > 1e-11 or last["stripped_max_gap"] < 0.1
            or last["predicted_gap_max_error"] > 1e-11):
        raise ArithmeticError("Unexpected inversion result")
    if any(not 0 < p["difference"] <= p["tail_bound"] for p in independent):
        raise ArithmeticError("Lattice and Fourier evaluations disagree")
    return dict(samples_per_period=SAMPLES, means=means, inversion=convergence,
                points=[[p.real, p.imag] for p in POINTS],
                lattice_point=[z.real, z.imag], fourier=fourier, lattice=independent)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))
