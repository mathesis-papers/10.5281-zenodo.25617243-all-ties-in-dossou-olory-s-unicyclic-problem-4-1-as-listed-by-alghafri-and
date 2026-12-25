# All ties in Dossou-Olory’s unicyclic Problem 4.1 as listed by Alghafri and Dossou-Olory. Extending the results of Zixuan He and Bhattacharjee et al. on connected induced subgraphs

**Authors:** Haobo Ma, Wenlin Zhang

We extend Zixuan He’s recurrence (3 December 2026, WRS-P002588-v1, Theorem 2) for Dossou-Olory’s Problem 4.1 (JCMCC 128 (2026), p. 141), listed by Alghafri and Dossou-Olory (arXiv:2612.00029v1, §8.4(4), p. 39), by parametrizing all ties by divisors. The problem minimizes the number of connected induced subgraphs of a unicyclic graph of order n with c cut vertices. Alghafri and Dossou-Olory settled 1≤c≤4 for n−c≥5 and c=n−4 (Corollaries 3 and 49), and Dossou-Olory settled c=n−3. Mogensen’s chain theorem applies whenever an optimal chain is unicyclic. For c>0 we give another proof of the description stated by Bhattacharjee et al. (Anaxia Research, 7 December 2026) in terms of a cycle, a path of c−1 edges and terminal leaves. Factoring the score difference shows that ties occur infinitely often but only for odd c, and their number up to order X grows more slowly than every positive power of X.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25617244](https://doi.org/10.5281/zenodo.25617244)
- Concept DOI: [https://doi.org/10.5281/zenodo.25617243](https://doi.org/10.5281/zenodo.25617243)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [alghafri-dossou-olory-2026-unicyclic-cut-minima](https://mathesis-omega-research.apps.chrono-ai.fun/papers/alghafri-dossou-olory-2026-unicyclic-cut-minima?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). All ties in Dossou-Olory’s unicyclic Problem 4.1 as listed by Alghafri and Dossou-Olory. Extending the results of Zixuan He and Bhattacharjee et al. on connected induced subgraphs. Mathesis, version 1. https://doi.org/10.5281/zenodo.25617244

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/Graph/UnicyclicMinimization/GlobalMinimum.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/Graph/UnicyclicMinimization/GlobalMinimum.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/Graph/UnicyclicMinimization/GlobalMinimum.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc79bb363f1a6fb35ea597aa419415430412049b/D5/S3/Combinatorics/Graph/UnicyclicMinimization/GlobalMinimum.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
