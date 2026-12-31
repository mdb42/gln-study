# What would change our minds?

The first three studies are open examples. The following tests are **proposals**, recorded before running them. No benchmark score follows from the worked examples.

## 1. Does the recovery depend on a lucky point?

The [missing prime experiment](experiments/missing-prime/README.md) uses $z=1/8+iy$ and $\operatorname{Re}(-1/z)=-3/8$. A single point can hide an unstable division.

- Fix $a=1/8$. For $b$ in $\{3/8,5/8,7/8,9/8\}$ choose $y=\sqrt{a/b-a^2}$. Then $\operatorname{Re}(-1/z)=-b$. Terms divisible by four vanish at both points.
- Keep $r$ and the odd prime coefficients fixed. Withhold every even entry. At 4, 8, 16, 32 and 64 harmonics record the numerator, denominator and estimate for each pair. Keep failed divisions visible.
- Report the worst absolute error across all four points at each cutoff. Compare each estimate with the published coefficient and run the inversion checks on the original separate grid. Treat any failed division or worst error above $10^{-8}$ at 64 terms as a failure of this numerical robustness test.
- For a negative control, evaluate at $z=2i$. Both it and its inverse lie on the imaginary axis. Every sine term vanishes, so neither sign can be distinguished there. Record the resulting zero denominator separately from the four informative pairs.

Success would support stability over this family of coordinates for one form. A different form needs its own test. In particular, its parity changes which modes vanish.

## 2. How far does an import count predict proof dependence?

The [import study](experiments/imports/README.md) identifies 27 additional local files reached from `Hecke.Main` compared with `Hecke.RealZeros`. Select one declaration in `RealZeros` before inspecting proof terms. Compare its original import closure with the larger environment obtained by also importing `Main`.

Trace named constants in the elaborated type and proof separately, using the same source and toolchain. Record the declaration origin of every reached constant. Compare definitions by name and body and report any trace coverage gaps. The existing declaration cannot acquire a dependence on a later import simply from being viewed in a larger environment. This is a negative control for the tracing method. If the trace reports such a dependence, investigate the extraction procedure first.

A second, more demanding test would elaborate the *same new proof* under both import lists. Additional instances or simplification rules could change its proof term. Keep changed terms, elaboration failures and unchanged results separately. This phase needs a verified build environment.

## 3. Can a solver choose a test that could prove it wrong?

The [constant term](experiments/constant-term/README.md) and missing prime examples both admit an easy check that the construction already guarantees. A solver could pass it without identifying the remaining mathematical constraint.

Prepare matched learning experiences from the same source situations. One version shows a complete solution. The other contrasts it with a plausible alternative and the decisive check. Match token and inference budgets. Reserve families before writing variants. Equivalent statements, alternate proofs and constructions that reveal the answer belong together. None of the public answers here should appear in a protected evaluation.

On each unseen family give the solver a valid case and a near miss separately. Ask for a proof or a refutation on the first attempt. The primary outcome is the fraction of pairs with **both** answers correct. Report proof success, refutation success and the four joint outcomes separately. Score selection of a discriminating test and correct use of hypotheses as secondary outcomes. Keep within-subject and cross-subject transfer separate.

A gain confined to refutations would be interesting even if proof success fell. It would not support a claim of improvement on both tasks. Before any training, specify the sample, power, learner, budgets, graders, retention interval and stopping rule. An independent review must check that prompts do not disclose the answer through formatting, names or retrieval.

[Back to the study](README.md)
