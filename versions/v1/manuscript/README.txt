All ties in Dossou-Olory's unicyclic Problem 4.1
as listed by Alghafri and Dossou-Olory
Extending the results of Zixuan He and Bhattacharjee et al. on connected induced subgraphs
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/

Build with Tectonic 0.17.0 using tectonic note.tex, or run pdflatex note.tex
twice. The bibliography is embedded.

Use Python 3.9 and NetworkX 3.2.1 for the finite checks.
Run python3 verify.py with assertions enabled.

For each order from 3 through 12 we add each possible missing edge to
each unlabelled tree. Every unicyclic graph arises because one can remove
any cycle edge to obtain a tree. We use the canonical form in Zixuan He,
Theorem 2, p. 6 (https://worldresearchstate.com/research/papers/WRS-P002588/v/1/).
Each rooted tree is encoded by the sorted tuple of its children's codes.
Take the least cyclic word of these tuples under rotations and reversals.

We enumerate connected nonempty subsets directly and use articulation
points to obtain the cut count. The program checks the least count and all
minimizing classes against the cycle for zero cuts and against Theorem 1
and Corollary 2 otherwise. The class counts by order are 1, 2, 5, 13, 33,
89, 240, 657, 1806 and 5026.

For 1 <= c <= 100 and 3 <= d = n-c <= 100 the program checks the first
differences and the minimizing leaf counts against all candidate scores.
For 4 <= n <= 200 and 1 <= c <= n-3 it compares the divisor enumeration
in Theorem 3 with direct minimization of those scores. The six ties have
(n,c) equal to (5,1), (28,19), (28,21), (44,29), (121,103) and (185,151).
The UTF-8 output with LF line endings has SHA-256
dce49f8d12dad8ac478f32adb03ef975edc1512a7bd767a64d43ce380366e745

The written proof covers all feasible orders. Section 5 distinguishes the
Lean results for the larger family and the algebra of the score differences
from the written reduction, divisor parametrization and frequency bounds.
