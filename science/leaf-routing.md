# Routing one exact pair at the critical mean degree

Connect two new leaves A and B to distinct fixed sites u and v of a known graph. Every edge supplies a single particle coherently shared between its ends in the same plus convention. Stations act separately using number-conserving instruments, local ancillas of definite number and classical messages. A successful flag must certify the pure pair (|10⟩ + |01⟩)/√2 on A and B after allowed corrections. The leaves keep their phase coherence. Averaging their local phases independently at the outset would destroy the resource.

**Result.** For a core drawn from G(n, 2/n), optimal success averaged over the graph is Θ(n⁻²ᐟ³). This concerns one specified pair. It does not follow from the extensive yield of pooled banks. The protocol allows unrestricted computation and arbitrary local control within a number sector.

## Exact formula on any finite core

Direct each edge toward its occupied mode. Let m count all edges, including both leaf edges. Group the 2ᵐ orientations by their indegrees at all stations except A and B. For each record with one particle left for the leaves, let a and b count the orientations with respective leaf occupations 10 and 01. The optimal probability is

> P = 2⁻ᵐ Σ 2 min(a,b).

To see necessity, retain every discarded mode in local number-conserving dilations. Refine a success by measuring all residual local totals. The output is pure, so this refinement leaves it intact. Subtracting the known ancillary inputs fixes all initial relay totals. The two output alternatives require initial leaf numbers differing by (+1,−1), forcing 10 and 01 since each leaf initially holds at most one. The effect for each refined outcome and output occupation is thus supported on its corresponding input sector. Completeness bounds the total drawn from each alternative by its initial probability. Successful branches must draw equal masses from them. This argument also covers adaptive decisions made before any number measurement.

To attain the bound, measure the relay totals first and reject if either count vanishes. In the remaining coherent state the two alternatives have squared amplitudes a/(a+b) and b/(a+b). The following measurements erase relay information without changing those odds.

1. Given the previous outcomes, compute the next relay's reduced states under the two separately normalized alternatives. Diagonalize their difference within its fixed local number.
2. Measure in a Fourier basis of this eigenbasis. Each diagonal entry of the difference in the new basis equals its trace divided by the dimension, hence zero. The outcome probabilities agree under both alternatives. Communicate the outcome and repeat, ignoring branches of zero probability.
3. All relay measurements have rank one on their occupied sectors. The leaves now share a pure superposition with the original odds and a known correctable phase. Attenuate the larger amplitude by √(min(a,b)/max(a,b)) with a diagonal success filter on A. This succeeds with probability 2 min(a,b)/(a+b).

Only the prior relay outcomes enter the basis choices. No one measures a microscopic orientation. The zero-diagonal idea is related to [Walgate et al., §III](https://arxiv.org/abs/quant-ph/0007098), here applied to a Hermitian difference to **hide** the binary alternative. For a triangle with two leaves, the nonzero two-sided count pairs are (1,1), (1,1), (2,1) and (1,2). Feasible sectors weigh 10/32, while success is 8/32.

## Upper bound from a directed exploration

Sample a fair orientation for counting. If an opposite leaf assignment exists at fixed relay totals, the changed edges have balanced flow at every relay and unit imbalance at the leaves. They contain a directed leaf-to-leaf path. This proves necessity. Reversing such a path proves feasibility. Given its direction, each prescribed core arc occurs with probability 1/n, independently on distinct unordered pairs.

Set h = ⌊n¹ᐟ³⌋. A union bound on simple paths from u to v of length at most 2h costs at most 2h/n. For a longer shortest path, explore forward from u through depth h, expanding only vertices of depth less than h. The search must reach depth h. Moreover the last h arcs of a shortest path lie entirely outside the discovered ball, since every prefix is shortest. Conditional on the exploration, edges among undiscovered vertices remain independent with their original law. A reverse exploration from v in that remainder must also reach depth h, since a shorter suffix would shorten the original path.

Each exploration is dominated by a branching process with independent Bin(n, 1/n) offspring, by padding the fresh trials toward undiscovered vertices. Its survival probability q at a generation updates to 1 − (1 − q/n)ⁿ ≤ q − q²/6 for n ≥ 2. The alternating binomial expansion through degree three gives the inequality. Taking reciprocals yields survival at depth h at most 6/h. Thus long paths contribute at most 36/h². The other direction has the same bound. Counting feasibility already upper bounds success.

## Lower bound from disjoint reversals

Multiple paths can overcount the smaller side of a record. To avoid this, set L = ⌊n¹ᐟ³/2⌋ and count simple directed u-to-v paths of lengths 1 through L, with the leaf arcs directed A to u and v to B. For a given such path, forbid any directed simple excursion of length at most L between distinct core vertices on it, in either order, using only off-path edges with internal vertices outside the path. Conditional on the prescribed arcs, the probability of any forbidden excursion is bounded by

> (L+1)² Σₛ₌₁ᴸ nˢ⁻¹ n⁻ˢ = (L+1)² L/n → 1/8.

The conditional estimate uses only fresh edges. The absence of excursions makes the short path unique, since any different short path would contain a first detour and return. Reversing the full path from A to B preserves the relay totals and the excursion condition, so the short reverse path is unique too. Consequently each counted orientation has a distinct partner on the opposite side **for that same graph and record**. These pairs count toward the minimum in the exact formula even when longer paths exist.

For each core length ℓ ≤ L there are (n−2)(n−3)…(n−ℓ) choices of internal vertices, with the empty product equal to one. The ratio to n^(ℓ−1) tends uniformly to one since L²/n → 0. Each choice has probability n^(−ℓ)/4 before excluding excursions. Summing the surviving probabilities therefore gives Ω(L/n), proving the claimed order. This matching is a counting argument. The quantum protocol never learns which path was counted.

## Reading and checking

[Bartlett, Rudolph and Spekkens, *Reference frames, superselection rules, and quantum information*, v3, §§II.B and III.C, Eq. (3.27)](https://arxiv.org/pdf/quant-ph/0610030) explain the single-particle coherence at issue. First compare a relay total with a measurement of all incident occupations. Then reverse a directed path and identify the two leaf charges that change. Independent terminal dephasing would make these alternatives a classical mixture.

Run `python3 verification/check_leaf_routing.py` from the repository root for the [companion checks](../verification/check_leaf_routing.py).

[Overview](../README.md)
