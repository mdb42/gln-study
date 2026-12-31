# Can a wave tell us the missing number at 2?

Suppose the coefficient at 2 disappears from a published table for a wave. Can we recover it? We hide **every even entry** so the answer cannot be obtained simply by division. At 16 harmonics, five odd prime entries, the wave's spectral parameter and its symmetries are enough for a remarkably close numerical estimate. The longer 64-harmonic check uses odd primes through 61.

[Replay instructions](#replay-and-limits) · [Code](check.py) · [Recorded output](result.json) · [What is a cusp form?](../constant-term/README.md)

## Where the primes enter the physics

[Sean Hartnoll and Ming Yang](https://arxiv.org/abs/2502.02661) study a model of gravity near a spacelike singularity. The approximation treats each spatial point separately. Changes in the geometry resemble a billiard ball bouncing inside half of a particular region in the hyperbolic plane. Quantizing this motion leads to a wave on a space of possible geometries. A point in the domain of this wave labels a configuration. Its horizontal coordinate does not measure seconds or distance from the centre of a black hole.

Reflecting the wave with a sign change across the billiard walls lets us work on the upper half-plane. Two coordinates $z$ and $-1/z$ must then have **the same value**. Ordinary periodicity $z\mapsto z+1$ gives Fourier modes at every positive integer. An additional family of symmetries, the Hecke operators, links their amplitudes. We choose a simultaneous eigenfunction, an odd Hecke–Maass cusp form for the full modular group.

In [equations (10) and (11)](https://arxiv.org/pdf/2502.02661#page=7), a normalization $c_1=1$ gives

$$
c_{mn}=c_m c_n\quad(\gcd(m,n)=1),\qquad
c_{p^{j+1}}=c_p c_{p^j}-c_{p^{j-1}}\quad(j\ge1).
$$

For instance $c_6=c_2c_3$, while $c_4=c_2^2-1$. Primes label the independent **inputs to this recurrence**. Other symmetries constrain which inputs are possible.

The physics paper goes further. In a [basis adapted to dilations](https://arxiv.org/pdf/2502.02661#page=14) the wavefunction involves the associated $L$-function on its critical line. The authors also describe an auxiliary gas with energies $\log p$. They [raise the possibility](https://arxiv.org/pdf/2502.02661#page=5) that it lives on a black-hole singularity. That physical interpretation remains speculative. The mathematical appearance of primes in the wave expansion has a precise derivation within the model.

## How to hide an entire prime

Use the lowest odd mode discussed in [Figure 4](https://arxiv.org/pdf/2502.02661#page=19), with $r\simeq9.53369526135$. Our numerical source is the [Booker, Strömbergsson and Venkatesh table](https://www2.math.uu.se/~ast10761/emaass/emaass.html). We compare the wave itself, whereas Figure 4 plots a function of the associated $L$-values.

In a convenient overall scale, write $z=x+iy$ and

$$
B_n(z)=e^{\pi r/2}\sqrt y\,K_{ir}(2\pi ny)\sin(2\pi nx),\qquad
u(z)=\sum_{n\ge1} c_n B_n(z).
$$

The sine controls oscillation across the page. The Bessel factor controls how strongly each mode contributes at a given height. A common scale keeps the numbers easy to compare.

Hide $c_2$ **and every multiple of 2**. Leaving $c_6$ visible would let us divide by $c_3$ and bypass the geometry. Keep $r$, the level, parity, normalization and only odd prime coefficients. Choose

$$
z=\tfrac18+iy,\qquad y=\sqrt{\tfrac13-\tfrac1{64}}.
$$

Then $|z|^2=1/3$, so $w=-1/z=-3/8+3iy$. This choice makes the missing coefficient appear **linearly**.

- At both points the sine vanishes whenever $4\mid n$. All powers $c_2^2,c_2^3,\ldots$ drop out.
- Every remaining even index is $2m$ with $m$ odd, so $c_{2m}=c_2c_m$.
- The odd terms can be built entirely from the retained data.

Put $\Delta B_n=B_n(z)-B_n(w)$. Inversion symmetry gives

$$
0=\underbrace{\sum_{m\ {\rm odd}}c_m\Delta B_m}_{A}
  +c_2\underbrace{\sum_{m\ {\rm odd}}c_m\Delta B_{2m}}_{B}.
$$

Here $B\simeq0.64347$ at 64 harmonics. Dividing $-A$ by $B$ gives **−1.068333551223571**. The published value rounds to **−1.0683335512235708** in Python. Even the 16-term calculation uses only the five odd primes 3, 5, 7, 11 and 13 plus the fixed background information.

The construction uses the familiar idea of recovering Fourier coefficients from automorphy. See [Booker, Strömbergsson and Venkatesh](https://math.stanford.edu/~akshay/research/bsv.pdf) for computational methods. This particular choice of two coordinates makes a small example we can work through by hand.

## Can the arithmetic spot a wrong answer?

With the published prime data rounded to 70 significant digits, the recurrence reconstructs all 367 composite entries through 455 from 87 prime entries and $c_1=1$. The maximum absolute difference from the table is below $3\times10^{-69}$. The data providers already test Hecke relations. This measures consistency and the number of coefficient slots saved, with no claim about bit counts or independent validation of their computation.

Next, reverse the sign at 2 and regenerate **every** composite. In both tables all 983 unordered products with $2\le m\le n$ and $mn\le455$ satisfy

$$
c_mc_n=\sum_{d\mid\gcd(m,n)}c_{mn/d^2}
$$

within $10^{-60}$. In fact the product tests must agree. If $v_2(n)$ counts factors of 2, changing the sign at 2 replaces $c_n$ by $(-1)^{v_2(n)}c_n$. Dividing an index by a square removes an even number of factors of 2. Every term in a given product identity therefore picks up the same sign. In particular $c_4$ stays fixed while $c_6$ flips.

For each cutoff $N$, estimate $c_2$ using the chosen pair, rebuild the wave using that estimate, and measure the largest $|u_N(z)-u_N(-1/z)|$ on 16 **other** points. The reversed control uses the negative of the published coefficient. Both columns use the same scale.

| Harmonics | Recovered $c_2$ | Largest gap with recovery | Largest gap with sign reversed |
| ---: | ---: | ---: | ---: |
| 4 | −1.0680083013 | 0.00570 | 1.71947 |
| 8 | −1.0683335528 | 0.000000570 | 1.71948 |
| 16 | −1.0683335512 | below $10^{-14}$ | 1.71948 |
| 32 | −1.0683335512 | below $10^{-14}$ | 1.71948 |
| 64 | −1.0683335512 | below $10^{-14}$ | 1.71948 |

The check uses all combinations of $x\in\{0.11,0.23,0.37,0.43\}$ and $y\in\{0.45,0.65,0.85,1.15\}$. The two views of the wave agree to numerical precision in one case. In the other, adding more harmonics leaves a visible mismatch.

## What this shares with gln

At the [pinned revision](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md), [`St_sys`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Steps.lean#L43) says that two cuspidal representations of $\mathrm{GL}_n$ over a number field coincide in this model exactly when their systems agree at all but finitely many finite places. The [local data](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean#L58-L63) are full multisets of Satake parameters. The [representations](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Statement.lean#L10-L16) are generated spaces of cusp forms. The source [derives the statement from `Strong`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Twists.lean#L116-L134), supplied by [`multiplicityOne`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Main.lean#L18-L20). This is source inspection only.

There are three different questions here.

1. **Existence.** Does a proposed prime list come from a genuine automorphic object? Our altered table illustrates how the Hecke products alone can be satisfied by construction.
2. **Uniqueness.** Among genuine representations, how much agreement forces equality? Strong multiplicity one uses agreement outside a finite set. This still asks for infinitely many places. In particular, `Has` itself permits exceptional places, so that statement alone cannot compute a missing entry at 2.
3. **Reconstruction.** Can we estimate a missing number using finitely many others? We supplied extra geometry and a known spectral parameter to do so for one classical rank-two mode. The calculation works independently of the new proof claims in `gln`. It tests neither general reciprocity nor the Riemann hypothesis.

The sine expansion forces the mean to vanish for both tables. The experiment distinguishes the tables by **inversion**. The [constant term experiment](../constant-term/README.md) separates these two tests.

## A possible learning experience

Give a solver two tables that pass every supplied product check. Ask it to propose a discriminating test **before** revealing inversion residuals. Then ask for a recovery and a precise account of the extra assumptions. Score the proposed test, the number and the justification separately. A memorized coefficient could earn the numerical point and fail the other two. Keep all disguises of this one mode in one family. This public example belongs in development material. No model evaluation or training took place.

## Replay and limits

Download [the original coeff9 data file](https://www2.math.uu.se/~astrombe/emaass/psl2z/coeff9) as plain text without changing its bytes. The [data index](https://www2.math.uu.se/~ast10761/emaass/emaass.html) lists the odd form with spectral parameter near 9.5336. From this directory run the following command with Python 3.11 or later.

```sh
python check.py /path/to/coeff9
```

The script checks the SHA-256 digest against the pinned value in [the recorded output](result.json) and parses the data as text. The raw table stays with the source. The calculation requires only the Python standard library.

The arithmetic check uses decimal coefficients rounded to 70 significant digits. The wave calculation uses binary64, so its last few digits depend on the platform. The replay allows an absolute error below 1e-10 for the recovered coefficient and below 1e-9 for the largest final inversion gap. The sign-reversed control must exceed 0.01. These are regression checks on an observed result.

For the numerical integral start from [DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9). Write the even integral as half the integral of $\exp(-s\cosh t+irt)$ over the real line, then shift the contour up by $i\theta$. The integrand is entire and decays on the vertical ends for $s>0$ and $0\le\theta<\pi/2$. Taking the real part gives

$$
e^{\pi r/2}K_{ir}(s)=e^{r(\pi/2-\theta)}
\int_0^\infty e^{-s\cos\theta\cosh t}\cos(rt-s\sin\theta\sinh t)\,dt.
$$

The trapezoidal rule uses $0\le t\le6$, $\theta=1.2$ and step $1/64$. Repeating the recovery without a shift at step $1/128$ changes the estimate by less than $10^{-12}$. This is a numerical cross-check. There is no certified error bound for the tails or quadrature here. The published spectral parameter and odd entries already carry information about this same form. This exercise cannot establish experimental evidence for the physical model or an independent discovery of the mode.

[Back to the study](../../README.md)
