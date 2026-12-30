# Reading Photon entanglement percolation

Start with [John Watrous, *The Theory of Quantum Information* (Cambridge, 2018)](https://cs.uwaterloo.ca/~watrous/TQI/). Read sections 6.1–6.2 on local operations and pure-state conversion. For a triangle, only the two cyclic orientations give identical indegrees. They span one ebit across a one-versus-two cut in that sector, which occurs one quarter of the time. The [sector formula](../science/results.md) recovers this example. The [entropy proof](../science/analysis.md) explains how many such ambiguities survive jointly.

Each row builds on the previous one. The first 11 steps connect the source to the experiment. The remaining 19 follow the proof from its key observation to the scope of the result.

## Background and preliminaries

| ID | Question | Understanding target |
| --- | --- | --- |
| M01 | What is one edge? | Identify two distinguishable modes for its photon. |
| M02 | Where is the particle? | Translate occupation into an oriented edge. |
| M03 | Which phase is random? | Group all incident modes at a vertex. |
| M04 | What coherences survive? | Match every local count. |
| M05 | How can banks read counts? | Project without resolving edge occupations. |
| M06 | What labels separate banks? | Encode each crossing direction on both sides. |
| M07 | How are internal edges constrained? | Subtract incoming crossing counts. |
| M08 | Why are the labels Schmidt indices? | Prove orthogonality and conditional factorization. |
| M09 | How large is a coefficient? | Count compatible internal completions. |
| M10 | Which conversion is allowed? | Apply majorization across the bank cut. |
| M11 | What constitutes success? | Distinguish typical linear yield from possible extraction. |

## Narrative and innovation

| ID | Question | Understanding target |
| --- | --- | --- |
| M12 | Which edges can vary? | Balance the disagreement subgraph. |
| M13 | What must a variable edge touch? | Decompose reversed arcs into cycles. |
| M14 | Why a factor two? | Price the required direction of a present edge. |
| M15 | What happens at criticality? | Sum the finite-size cycle bound. |
| M16 | How does rank limit filtering? | Refine each local branch. |
| M17 | How can entropy be charged? | Reveal marked crossing edges in order. |
| M18 | What extra data hurt prediction? | Supply every other marked orientation. |
| M19 | How long a return path? | Balance exponential path growth against its endpoint. |
| M20 | What survives a reversal? | Preserve all conditioning data. |
| M21 | Which bias ensures fairness? | Count configurations with a distinguished cycle. |
| M22 | Why need two moments? | Transfer prediction error to ordinary sampling. |
| M23 | What can two paths share? | Classify endpoint and internal runs. |
| M24 | Which overlaps are costly? | Count forced vertices per internal run. |
| M25 | Why is expected information linear? | Add conditional errors over crossing edges. |
| M26 | How does deletion change a count? | Identify posterior binary surprise. |
| M27 | Why is variability controlled? | Resample one potential edge at a time. |
| M28 | How does one draw suffice? | Concentrate the difference of three counts. |
| M29 | Which labels are kept? | Filter a high-weight set of small coefficients. |
| M30 | What establishes the transition? | Combine conversion with the subcritical rank bound. |

[Theorem](../science/results.md) · [From directed cycles to usable entropy](../science/analysis.md) · [Reproduction](../README.md)

## Exact pairs between two leaves

Use [Bartlett, Rudolph and Spekkens (2007), *Reference frames, superselection rules, and quantum information*](https://arxiv.org/pdf/quant-ph/0610030), §§II.B and III.C alongside the existing milestones. Start with a triangle. Group its orientations by relay indegrees, then reverse the unique short path in an isolated record. Explain why a second route can change the count without increasing the smaller mass.

[Work through the argument](../science/leaf-routing.md).
