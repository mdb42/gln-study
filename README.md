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

## What the results mean

The source observations refer to [revision `9924a353`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md). The classical examples illustrate questions that arise in the source. They can be checked independently of its proof claims. These studies do not establish the correctness, scope or novelty of those proofs.

We are also interested in whether contrasting two plausible solutions helps a language model choose a better test on **unfamiliar mathematics**. The [next experiments](EXPERIMENTS.md) describe what could count as evidence. Public worked examples are development material. No training or model-performance result is reported here.

## Review and corrections

This is an early research notebook. OpenAI Codex assisted with the investigations, code, writing and checks. Additional same-model reviews examined the numerical examples. Independent expert review remains open. The initial calculations ran on Python 3.13.5 and Git 2.49.0 for Windows.

For a discrepancy, please identify the study, revision, command, environment, expected result and observation. A small counterexample is particularly useful. Keep third-party datasets at their sources and omit private material.
