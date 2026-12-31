# Can we make a cusp form by subtracting an average?

A wave can have the right symmetry and the wrong average. Take away the average and the symmetry can break. This happens for a classical example where we can predict exactly how far apart the two answers will be.

Run `python check.py` in this directory with Python 3.11 or later. It needs no downloads. Compare [the code](check.py) and [one recorded run](result.json). The run uses ordinary floating-point arithmetic.

## What “cuspidal” means

Imagine walking around a circular track, recording a wave's height. The average over one lap is the **constant term**. A pure sine wave has average zero. Adding three to it makes the average three without changing any of the oscillations.

For a wave $f$ on the upper half-plane with period one, each height $y>0$ gives a different track. The constant term is the function

$$
a_0(y)=\int_0^1 f(x+iy)\,dx.
$$

The word *constant* refers to $x$. The average can depend on $y$.

In the standard modular domain the left and right edges high up are identified. A horizontal lap has hyperbolic length $1/y$, which shrinks toward zero as $y$ increases. That narrowing end is a **cusp**. For a weight-zero Maass form on the full modular group there is one cusp up to symmetry. Cuspidality requires $a_0(y)=0$ at **every** height. For groups with several inequivalent cusps one checks each in the corresponding coordinates.

A second condition is already part of being a modular wave. The points $z$ and $S z=-1/z$ describe the same place, so $f(z)=f(Sz)$. This is where subtracting an average can go wrong.

## The test

Start with the weight-zero Eisenstein series at $s=2$. For $z=x+iy$, set

$$
E(z)=\frac{1}{2\zeta(4)}\sum_{(c,d)\in\mathbb Z^2\setminus\{(0,0)\}}
\frac{y^2}{|cz+d|^4}.
$$

Inversion simply reindexes the lattice. The series has constant term

$$
C(y)=y^2+\frac{\pi\zeta(3)}{2\zeta(4)y}.
$$

Form $R(z)=E(z)-C(y)$. Its horizontal mean is zero. But $S$ usually changes the height, so

$$
R(z)-R(Sz)=C\left(\frac{y}{|z|^2}\right)-C(y).
$$

For a direct counterexample take $z=2i$. Inversion takes it to $i/2$. Here the difference is $-15/4+3\pi\zeta(3)/(4\zeta(4))$, approximately $-1.13$. Its sign is exact. The integral comparison $\zeta(3)<1+\int_1^\infty t^{-3}\,dt=3/2$ and $\zeta(4)>1$ give $\pi\zeta(3)/(2\zeta(4))<3\pi/4<5/2$. Checking only points on the unit circle would completely miss this failure.

| Function | Mean at height 0.65 | Largest inversion gap at 16 points |
| --- | ---: | ---: |
| Full $E$ | 3.10645 | below $10^{-14}$ |
| After subtracting $C$ | below $10^{-14}$ in magnitude | 1.22815 |

Neither row is a cusp form. The first fails the mean condition. The second fails modular symmetry. For a positive example, the [odd Maass form](../missing-prime/README.md) has a sine expansion with zero average and satisfies inversion. Its sign-reversed control still has zero average. That study tested inversion, a distinction the present example makes visible.

## Two ways to check the calculation

1. **Fourier series.** Specialize [Cormac O’Sullivan, equation (1.13)](https://arxiv.org/pdf/1803.08210#page=3) to $s=2$, divide by the completion factor and combine positive and negative modes. With $\sigma_{-3}(n)=\sum_{d\mid n}d^{-3}$ the result is

$$
R(z)=\frac{180}{\pi^2}\sum_{n=1}^{\infty}
n\sigma_{-3}(n)e^{-2\pi ny}
\left(1+\frac{1}{2\pi ny}\right)\cos(2\pi nx).
$$

The script compares cutoffs 4, 8, 16 and 32 on a fixed grid. The mean uses 128 equally spaced samples per period at four heights. No retained positive frequency is a multiple of 128. This makes its sampled mean zero in exact arithmetic. Agreement with the predicted gap is an algebraic consequence of the full inversion check.

2. **Lattice sum.** At $0.23+0.65i$, sum the original definition over squares of radii 16, 64 and 256. Dividing by $\zeta(4)$ accounts for multiples of primitive pairs. On the square shell of radius $k$ there are $8k$ terms. The quadratic form $|cz+d|^2$ has determinant $y^2$ and trace $1+|z|^2$, so its least eigenvalue is at least $y^2/(1+|z|^2)$. Bounding the remaining sum of $k^{-3}$ by an integral gives a tail at radius $M$ of at most

$$
\frac{2(1+|z|^2)^2}{\zeta(4)y^2 M^2}.
$$

At radius 256 the observed difference from the Fourier value was $2.06\times10^{-5}$, below the lattice bound $1.46\times10^{-4}$. This is a separate normalization check. The lattice bound covers only that series. Neither the floating-point rounding nor the Fourier truncation error is included. The exact counterexample comes from the transformation law above.

## Follow the word into gln

In the [pinned definition of `HasVanishingConstantTerms`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean#L27-L47), a lap becomes an average over matrices. For each cut $0<i<n$, put an $i$ by $(n-i)$ block $X$ above the diagonal in the [identity matrix](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean#L17-L24). The condition is

$$
\int_D \phi\left(\begin{pmatrix}I_i&X\\0&I_{n-i}\end{pmatrix}g\right)\,dX=0
\quad\text{for every }g.
$$

The domain $D$ takes the adelic entries of $X$ modulo the number field. At rank three there are two cuts, $1+2$ and $2+1$. Testing a single cut or a single translate would leave a gap. In the source's representation model $V/W$, `Rep.Cuspidal` also requires positive rank and $W=0$. The vanishing condition applies to every function in $V$.

The [reciprocity clause](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/NumberFields/ReciprocityModels/AdicStatement.lean#L26-L35) pairs **irreducibility** of a Galois representation with the existence of a **cuspidal** automorphic realization for the matching parameters. The clause assumes geometric, semisimple, isobaric and matching data. See also [the enclosing result](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L190-L196) and [Chao Li’s notes, Definition 81 and the discussion of reciprocity](https://www.math.columbia.edu/~chaoli/docs/AutomorphicForm.html).

The rank-two experiment illustrates a definition. It supplies no evidence for the full reciprocity claim or for the extra algebraicity condition. The Eisenstein series here and the odd Maass wave have different parity and spectral parameters.

[Back to the study](../../README.md)
