# Which files travel with a theorem in gln?

How can a 34-file calculation and a 61-file calculation both describe the same Hecke result? The answer turns on **which imports the starting file requests**. The theorem still has a substantial hypothesis in both settings.

## What was known

[Antoine Olivier’s audit table](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/README.md#L9-L17) already reports 649 modules for RH and Hecke, 2,535 for effective abc, and 61 for a conditional Hecke check. Olivier also identifies the Weil bound as a hypothesis. We reproduce the source-file counts here. We did not rerun his proof checkers.

**Our contribution** is a direct comparison of the sets, including the 34 files reached from `RealZeros` alone and the 27 additional files reached from `Main`. The method is ordinary graph traversal. The counts describe one revision and one selection of starting points. We make no claim of priority for these observations.

## What the script counts

We took the starting modules from the [RH](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyRH649.lean), [abc](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyABC.lean) and [Hecke](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyRealZeros.lean) examples in Antoine Olivier's audit repository. The script fixes those choices locally. Subsequent edits to the examples cannot change the calculation.

### Measurement I1

> **Import closures at [`9924a353`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md).** Count the starting module and all distinct `gln` modules reached by following its imports. The RH and abc starting points below reach 649 and 2,535 files respectively, with empty intersection. The 34 files reached from `Hecke.RealZeros` form a proper subset of the 61 reached from `Hecke.Main`. All 61 occur in the RH set.

| Starting point in gln | Local files, including the starting file |
|---|---:|
| [Classical RH](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean) | 649 |
| [Effective abc for number fields](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/NumberFields/Effective/Main.lean) | 2,535 |
| Intersection of those two sets | 0 |
| [Hecke.RealZeros](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/RealZeros.lean) | 34 |
| [Hecke.Main](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Main.lean) | 61 |
| Union of the two Hecke sets | 61 |

Olivier’s [Hecke example](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyRealZeros.lean#L1-L18) imports both modules. [`Main` imports `RealZeros` directly](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Main.lean#L1-L6), so their union has 61 files. The difference of 27 measures a bundle of imports. How many files a proof actually needs remains open.

## Which theorem do the imports support?

### Source statement I2

> **Conditional Hecke result in `gln`, paraphrased.** Assume the source’s Artin reciprocity and idèle instances and a bound `WeilBound K` for **every** number field $K$. For each number field $F$ and each Hecke character $\psi$ of $F$, there exists a meromorphic function $L$ on $\mathbb C$ agreeing with its Hecke Dirichlet series for $\operatorname{Re}(s)>1$. At every $s$ for which $\psi$ is not the norm power $N^{s-1}$ on ideals prime to its modulus, $L$ is analytic. At each such $s$ with $\operatorname{Re}(s)>1/2$, it is also nonzero.

The exception is part of [the precise definition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Statement/HeckeRiemannHypothesis.lean#L21-L29). The bound is [an upper estimate on a weighted sum over degree-one primes](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Defs.lean#L12-L15). Follow the same input through three declarations.

| Location | Where the hypotheses enter |
| --- | --- |
| [`RealZeros`, parameters](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/RealZeros.lean#L7-L13) and [conclusion](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/RealZeros.lean#L64-L69) | The two typeclass instances and the family of bounds $W$ are inputs. |
| [`Hecke.Main`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Main.lean#L16-L23) | Lean can infer the instances in this environment. The Hecke result still takes $W$. The separate classical zeta result only requires the bound over $\mathbb Q$. |
| [`Assembly`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean#L12-L18) and [the RH starting file](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L7-L11) | The source supplies `Join.weilBound` for the Hecke statement and its specialization to $\mathbb Q$ for classical RH. |

This traces the written statements and applications. The import count cannot establish the bound, the validity of the derivation or the historical novelty of the reduction.

## Reproduce the table

Use Python 3.11 or later, Git and a local copy of gln containing commit `9924a353b78b2920c20fdf585ae0e302d6206451`. A checkout of the Lean sources is unnecessary. From this directory, run

```sh
python check_imports.py /path/to/gln
```

If you need a local copy, these commands request the pinned Git objects. The source repository is large.

```sh
git init gln
git -C gln fetch --depth 1 https://github.com/constantterm/gln.git 9924a353b78b2920c20fdf585ae0e302d6206451
python check_imports.py gln
```

[The script](check_imports.py) reads committed source with Git, recognizes the import syntax used at this revision and visits each reachable local module once. It excludes Lean, Mathlib and the external example files. It checks all eight counts and exits with an error if any differ. No Lean build is required.

This test measures file organization. An imported file can contain thousands of unused declarations. Equally, two disjoint file sets can share Mathlib results, definitions expressed in different words or the same mathematical trick. A train/test split justified only by the zero in the table would miss all three possibilities. A stronger test would compare the statements, constructions and proof dependencies of the specific results on each side.

[Back to the study](../../README.md)
