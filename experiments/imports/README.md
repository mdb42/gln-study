# Which files travel with a theorem in gln?

Start with two small Lean files that import different parts of [constantterm/gln](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md). Follow each import down to the last local source file. For the RH and abc examples below, **none of those local files overlap**. A third example shows how changing one import changes the count by nearly 80%.

We took the starting modules from the [RH](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyRH649.lean), [abc](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyABC.lean) and [Hecke](https://github.com/antoine-olivier/riemann-abc-audit/blob/23a5ece1a15476e00bfa244286686321f6e75acc/lean/VerifyRealZeros.lean) examples in Antoine Olivier's audit repository. The script fixes those choices locally. Subsequent edits to the examples cannot change the calculation.

| Starting point in gln | Local files, including the starting file |
|---|---:|
| [Classical RH](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean) | 649 |
| [Effective abc for number fields](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/NumberFields/Effective/Main.lean) | 2,535 |
| Intersection of those two sets | 0 |
| [Hecke.RealZeros](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/RealZeros.lean) | 34 |
| [Hecke.Main](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Main.lean) | 61 |
| Union of the two Hecke sets | 61 |

Why do both 34 and 61 make sense? The Hecke example imports both modules. Following `Main` already reaches all 34 files under `RealZeros` and adds 27 others. All 61 occur in the RH set. The example still takes a Weil bound as an input. The larger import count tells us nothing about whether someone proved that bound.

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
