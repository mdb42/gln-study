# Can a wave tell us the missing number at 2?

Suppose the coefficient at 2 disappears from a published table for a wave. Can we recover it? We hide **every even entry** so the answer cannot be obtained simply by division. At 16 harmonics, five odd prime entries, the wave's spectral parameter and its symmetries are enough for a remarkably close numerical estimate. The longer 64-harmonic check uses odd primes through 61.

[Replay instructions](#replay-and-limits) · [Code](check.py) · [Recorded output](result.json) · [What is a cusp form?](../constant-term/README.md)

## What was known

- **Recovering coefficients by symmetry.** [Then, pp. 4–5](https://arxiv.org/pdf/math-ph/0305047#page=4) describes Hejhal’s use of inversion equations and earlier computations combining automorphy and Hecke relations. The difference of two basis values used below already appears after equation (1.5).
- **Recovering missing prime data.** [Booker, section 5.1](https://people.maths.bris.ac.uk/~maarb/public/papers/modularity.pdf#page=40) fits missing Euler factors using a functional equation. [Hartnoll and Yang, section 5.2](https://arxiv.org/pdf/2502.02661#page=19) recover coefficients from critical-line values. These approaches use different inputs.
- **The reference data.** [Booker, Strömbergsson and Venkatesh](https://math.stanford.edu/~akshay/research/bsv.pdf#page=3) describe the computation of Maass forms. We use their published coefficients and spectral parameter.

**Our contribution** is a worked example that reduces the recovery at 2 to a single linear equation, paired with a wrong-sign control that passes every Hecke product test. The choice of coordinates and comparison are the parts to reproduce here. We have not established priority for either.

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

### Lemma M1

> **One missing coefficient.** Let $u$ have the odd Fourier expansion above, with $c_1=1$ and $c_{mn}=c_mc_n$ for coprime indices. Take $z=1/8+i\sqrt{1/3-1/64}$ and $w=-1/z$. Assume $u(z)=u(w)$. Put $\Delta B_n=B_n(z)-B_n(w)$. Over positive odd $m$, let $A$ sum $c_m\Delta B_m$ and $B$ sum $c_m\Delta B_{2m}$. Assume all these series converge absolutely. Then $A+c_2B=0$. If $B\ne0$, the odd coefficients and $r$ determine $c_2=-A/B$.

**Proof.** At both points the sine vanishes whenever $4\mid n$. Every remaining even index is $2m$ with $m$ odd, so $c_{2m}=c_2c_m$. Separating the series gives

$$
0=u(z)-u(w)=\underbrace{\sum_{m\ {\rm odd}}c_m\Delta B_m}_{A}
  +c_2\underbrace{\sum_{m\ {\rm odd}}c_m\Delta B_{2m}}_{B}.
$$

Divide when $B\ne0$. $\square$

The condition on $B$ matters. Had we chosen $z=2i$ and $w=i/2$, every sine would vanish and the equation would read $0=0$. In the actual computation we truncate **by harmonic index**. Thus $A_N$ uses $m\le N$ and $B_N$ uses $2m\le N$. The numerical value $B_{64}\simeq0.64347$ describes this finite sum. We do not certify a bound for the infinite tail.

## Can the arithmetic spot a wrong answer?

With the published prime data rounded to 70 significant digits, the recurrence reconstructs all 367 composite entries through 455 from 87 prime entries and $c_1=1$. The maximum absolute difference from the table is below $3\times10^{-69}$. The data providers already test Hecke relations. This measures consistency and the number of coefficient slots saved, with no claim about bit counts or independent validation of their computation.

### Lemma M2

> **An ambiguity in the product tests.** Suppose $c_mc_n=\sum_{d\mid\gcd(m,n)}c_{mn/d^2}$ for all positive integers $m,n$. For any completely multiplicative function $\lambda$ taking values $+1$ and $-1$, the sequence $b_n=\lambda(n)c_n$ satisfies the same identity.

**Proof.** Since $\lambda(d)^2=1$, every summand picks up the factor $\lambda(mn/d^2)=\lambda(m)\lambda(n)$, exactly the factor on the left. $\square$

Take $\lambda(n)=(-1)^{v_2(n)}$, where $v_2(n)$ counts factors of 2. This is the generalized Liouville function for the prime set $\{2\}$ in [Borwein, Choi and Coons, p. 2](https://arxiv.org/pdf/0809.1691#page=2). It fixes $c_4$ and flips $c_6$. The lemma is an elementary consequence of complete multiplicativity. It makes no claim that the altered coefficients represent a modular form.

### Numerical check M3

> **Recorded observation.** The tables built from the published primes and from the sign-reversed primes each pass all 983 unordered product checks with $2\le m\le n$ and $mn\le455$ to absolute tolerance $10^{-60}$. At cutoff 64 the recovered coefficient was $-1.068333551223571$, against a reference value of $-1.0683335512235708$ rounded to binary64. The largest inversion gap on the 16 other points was below $10^{-14}$ with the recovered value and about $1.72$ with the reversed sign.

For each cutoff $N$, estimate $c_2$ with $-A_N/B_N$, rebuild the wave using that estimate, and measure the largest absolute difference between $u_N(z)$ and $u_N(-1/z)$. The reversed control uses the negative of the published coefficient and regenerates **every** composite. Both columns use the same scale.

| Harmonics | Recovered $c_2$ | Largest gap with recovery | Largest gap with sign reversed |
| ---: | ---: | ---: | ---: |
| 4 | −1.0680083013 | 0.00570 | 1.71947 |
| 8 | −1.0683335528 | 0.000000570 | 1.71948 |
| 16 | −1.0683335512 | below $10^{-14}$ | 1.71948 |
| 32 | −1.0683335512 | below $10^{-14}$ | 1.71948 |
| 64 | −1.0683335512 | below $10^{-14}$ | 1.71948 |

The check uses all combinations of $x\in\{0.11,0.23,0.37,0.43\}$ and $y\in\{0.45,0.65,0.85,1.15\}$. The two views of the wave agree to numerical precision in one case. In the other, adding more harmonics leaves a visible mismatch.

## What this shares with gln

### Theorem M4

> **Strong multiplicity one, classical.** Let $F$ be a number field. Let $\pi$ and $\pi'$ be irreducible cuspidal automorphic representations of $\mathrm{GL}_n(\mathbb A_F)$. If their local components are isomorphic at all but finitely many places, then $\pi$ and $\pi'$ are isomorphic.

This predates `gln`. See [Rajan’s introduction](https://arxiv.org/pdf/math/0210235#page=1) for the attribution to Jacquet, Piatetski-Shapiro and Shalika, and [Cogdell, Theorem 9.3](https://people.math.osu.edu/cogdell.1/fields-www.pdf#page=78) for a proof using Rankin–Selberg $L$-functions. We use the theorem to explain the question of uniqueness. The calculation in Lemma M1 uses only the indicated Fourier identities and symmetry.

### Source statement M5

> **`St_sys` in `gln`, paraphrased.** Fix a number field and positive rank $n$. Each `CuspRep` in this model has a system of local parameters. Given any two such objects and systems they carry, the objects are equal exactly when their parameter multisets agree at all but finitely many finite places.

Compare [the source statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Steps.lean#L43) with Theorem M4. The classical conclusion is an isomorphism. Here [`CuspRep`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Statement.lean#L10-L16) records a generated **set** of cusp forms. [`IsCuspForm`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean#L38-L46) explicitly excludes the zero function. This explains why calling the set itself a vector space would be inaccurate. The [local data](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean#L58-L63) are full multisets of Satake parameters.

The source [derives the statement from `Strong`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Twists.lean#L116-L134), supplied by [`multiplicityOne`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/NumberFields/AutomorphicForms/StrongMultiplicityOne/Main.lean#L18-L20). We inspected these declarations. We have not independently verified the proof or the full comparison between the two representation models.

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

The arithmetic check uses decimal coefficients rounded to 70 significant digits. The wave calculation uses binary64, so its last few digits depend on the platform. The replay requires an absolute error below 1e-10 for the recovered coefficient and a largest final inversion gap below 1e-9 for the published and recovered series. The sign-reversed control must reach at least 0.01. These are regression checks on an observed result.

For the numerical integral start from [DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9). Write the even integral as half the integral of $\exp(-s\cosh t+irt)$ over the real line, then shift the contour up by $i\theta$. The integrand is entire and decays on the vertical ends for $s>0$ and $0\le\theta<\pi/2$. Taking the real part gives

$$
e^{\pi r/2}K_{ir}(s)=e^{r(\pi/2-\theta)}
\int_0^\infty e^{-s\cos\theta\cosh t}\cos(rt-s\sin\theta\sinh t)\,dt.
$$

The trapezoidal rule uses $0\le t\le6$, $\theta=1.2$ and step $1/64$. Repeating the recovery without a shift at step $1/128$ changes the estimate by less than $10^{-12}$. This is a numerical cross-check. There is no certified error bound for the tails or quadrature here. The published spectral parameter and odd entries already carry information about this same form. This exercise cannot establish experimental evidence for the physical model or an independent discovery of the mode.

[Back to the study](../../README.md)
