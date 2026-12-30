# Photon entanglement percolation

**Mean degree two is the threshold for two banks to recover an extensive number of Bell pairs after losing every vertex phase.** Ordinary connectivity alone does not predict this transition.

Draw an Erdős–Rényi network with one delocalized photon per edge. All modes at a vertex undergo the same unknown uniform phase rotation. After that loss of coherence, pool the vertices into two predetermined equal banks. The banks measure photon totals at each vertex, filter the resulting state and concentrate entanglement.

Above mean degree two this yields linearly many exact Bell pairs with high probability from one network. At or below two even a nonvanishing probability for linear yield is impossible. This result allows arbitrary joint processing within each bank. It gives no remote routing guarantee for two individual vertices.

## Follow the argument

[Model and theorem](science/results.md) · [From directed cycles to usable entropy](science/analysis.md) · [Prior work](references/README.md) · [Source bridge and 30 milestones](learning/README.md) · [Reading map](llms.txt)

## Reproduce the example

Python 3.10+ enumerates all orientations of a path, triangle and square. Mean Schmidt information across a single-vertex cut is 0, 0.25 and 0.125 bits respectively. The asymptotic proof uses balanced banks.

```sh
python3 verification/check.py
```

## Exact pairs between two leaves

Optimal success on G(n, 2/n) is Θ(n⁻²ᐟ³). On a triangle the protocol delivers 8/32, although feasible records weigh 10/32.

Relay totals turn graph orientations into coherent alternatives. See also [Single-Particle-Bell-Relay](https://github.com/GoGoKo699/Single-Particle-Bell-Relay). Adaptive local measurements and a one-leaf filter turn those alternatives into a usable Bell pair.

[Result and argument](science/leaf-routing.md) · [Reproducible checks](verification/check_leaf_routing.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
