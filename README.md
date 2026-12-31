# gln-study

What can we learn from [constantterm/gln](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md) about how mathematical reasoning works? This independent study follows definitions into the Lean source, turns them into small experiments, and asks which checks can distinguish a valid argument from a convincing mistake.

**Start with [What does “cuspidal” mean?](experiments/constant-term/README.md)** A wave has a nonzero average. Subtract it. The new wave now has the desired average, but two coordinates for the same point give different answers. The example takes a few lines of algebra to check and runs offline.

## Experiments

| Question | Observation | What you need |
| --- | --- | --- |
| [Can we make a cusp form by subtracting an average?](experiments/constant-term/README.md) | Removing the constant term of a particular Eisenstein series breaks inversion symmetry. | Python |
| [Can geometry recover a hidden prime coefficient?](experiments/missing-prime/README.md) | Reversing one sign passes all 983 arithmetic checks. A geometric test detects it and recovers the coefficient numerically. | Python and one [published table](https://www2.math.uu.se/~ast10761/emaass/emaass.html) |
| [Which files travel with a theorem?](experiments/imports/README.md) | Two starting modules for RH and abc reach disjoint sets of local files. Changing a Hecke import changes the count from 34 to 61. | Python, Git and the pinned source |

Use Python 3.11 or later. No package installation, Lean build or training run is required. From the repository root, the first experiment runs with

```sh
python experiments/constant-term/check.py
```

The script prints JSON and exits with an error if a check fails. Each study links its inputs, method, limitations and replay instructions. The numerical studies include [an Eisenstein run](experiments/constant-term/result.json) and [a Maass run](experiments/missing-prime/result.json). The last digits can vary across machines.

## Statements and prior work

Each numbered block states one claim. Follow the links to read its hypotheses, proof or measurement and the closest prior work we identified.

| Study | Prior work | What we contribute |
| --- | --- | --- |
| [Constant term](experiments/constant-term/README.md#what-was-known) | Classical Eisenstein expansion and an existing construction that subtracts the mean | [Height criterion C1](experiments/constant-term/README.md#proposition-c1), [counterexample C2](experiments/constant-term/README.md#corollary-c2) and [numerical check C3](experiments/constant-term/README.md#numerical-check-c3) |
| [Missing prime](experiments/missing-prime/README.md#what-was-known) | Recovery by automorphy, Hecke relations and [strong multiplicity one M4](experiments/missing-prime/README.md#theorem-m4) | [One-equation recovery M1](experiments/missing-prime/README.md#lemma-m1), [sign ambiguity M2](experiments/missing-prime/README.md#lemma-m2) and [numerical check M3](experiments/missing-prime/README.md#numerical-check-m3) |
| [Import closures](experiments/imports/README.md#what-was-known) | Olivier’s 649, 2,535 and 61 module counts | [Measurement I1](experiments/imports/README.md#measurement-i1) isolates the 34-file subset and the extra 27 files |

Three blocks state what we read in `gln` itself. [C4](experiments/constant-term/README.md#source-statement-c4) relates irreducibility and cuspidality. [M5](experiments/missing-prime/README.md#source-statement-m5) compares the source’s model of strong multiplicity one with the classical theorem. [I2](experiments/imports/README.md#source-statement-i2) spells out the hypothesis and exceptional case in a conditional Hecke result.

**Novelty.** Our contributions so far are worked deductions, comparisons and reproducible tests. We make no priority claim for a mathematical theorem. A new formalization, a new proof and a new result would each require separate historical evidence.

## What the results mean

The source observations refer to [revision `9924a353`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md). The classical examples illustrate questions that arise in the source. They can be checked independently of its proof claims. These studies do not establish the correctness, scope or novelty of those proofs.

We are also interested in whether contrasting two plausible solutions helps a language model choose a better test on **unfamiliar mathematics**. The [next experiments](EXPERIMENTS.md) describe what could count as evidence. Public worked examples are development material. No training or model-performance result is reported here.

## Review and corrections

This is an early research notebook. OpenAI Codex assisted with the investigations, code, writing and checks. Additional same-model reviews examined the numerical examples. Independent expert review remains open. The initial calculations ran on Python 3.13.5 and Git 2.49.0 for Windows.

For a discrepancy, please identify the study, revision, command, environment, expected result and observation. A small counterexample is particularly useful. Keep third-party datasets at their sources and omit private material.

**Correction, 2026-12-31.** The first version called the objects in [M5](experiments/missing-prime/README.md#source-statement-m5) “generated spaces of cusp forms.” The definition excludes the zero function, so “generated sets of nonzero cusp forms” is more precise. This correction leaves the numerical results unchanged.
