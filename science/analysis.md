# From directed cycles to usable entropy

Existence of a cycle permits a coherent reversal. It does not by itself ensure any appreciable Schmidt weight. We show that many individual crossing directions stay uncertain, even with extra side information.

## Marking edges

Mark every potential edge independently with probability δ small enough that $`\lambda=(1-\delta)c/2\gt1`$. Reveal the marks. They are independent of G and O. Apply the chain rule to marked present crossing edges and condition each term further on all other marked orientations, including internal ones. This lower-bounds $`H(Z\mid D,G)`$ by the sum over potential crossing edges of their marked-presence probabilities times their mean binary conditional entropies given this information, the graph and D.

Fix such an edge e conditioned on being marked and present. Let C count directed cycles through e with a simple unmarked return path of length $`l=\lceil\log_\lambda n\rceil`$. Averaged over the remaining graph, each required arc is available with probability $`\lambda/n`$, independently across distinct unordered pairs. Thus

```math
\mathbb E C=(n-2)_{l-1}(\lambda/n)^l=\Theta(1).
```

Weight outcomes by C and choose one of the counted cycles. Equivalently count outcomes with one cycle distinguished. Reversing that cycle is a weight-preserving bijection exchanging the direction of e and leaving all conditioning data unchanged. Any predictor of that direction from the data therefore satisfies

```math
\mathbb E[C\,1_{\rm error}]=\mathbb E C/2,\qquad
\Pr({\rm error})\ge(\mathbb E C)^2/(4\mathbb E C^2).
```

The second moment bound below gives a constant error even for the best predictor. Binary entropy dominates the smaller posterior probability. Since the expected number of marked crossing edges is of order n, the chain rule gives $`\mathbb E I\ge an`$ for some fixed positive a.

## Bounding path overlaps

Fix a first return path and condition on its presence and direction. Bound the expected number of second paths. A shared edge in reverse makes the path impossible. Otherwise shared edges form maximal common directed runs along the second path, which must also be consecutive on the first by simplicity. Count the identical path separately at cost one.

Each run touching an endpoint has its position fixed on both paths once its length is known. There are at most two. Suppose there are h internal runs and s shared edges overall. Internal runs have at most $`l^{3h}`$ choices of starts on each path and lengths, in their order on the second path. For any consistent specification, at least $`s+h`$ interior vertices are fixed, since distinct runs have disjoint vertices. Remaining choices cost at most $`n^{l-1-s-h}`$. Each path with this exact overlap needs $`l-s`$ independent fresh arcs. Its contribution after summing free vertices is bounded by

```math
(\lambda^l/n)\,n^{-h}\lambda^{-s}.
```

Even dropping the discount for internal lengths, the two endpoint lengths sum geometrically including zero. The internal sum is bounded by $`\sum_{h\ge0}(l^3/n)^h`$ for large n. The conditional expected count is bounded uniformly, proving $`\mathbb E C^2=O(1)`$ by summing over first paths.

## Why the information concentrates

Let $`U=\log |F_G(D)|`$. Resample each independent potential edge variable (absent or one of two directions) in turn. Compare with deleting it. When present the increment over deletion is exactly minus the log posterior probability of its realized direction given G and D. This follows by keeping only orientations with that direction and subtracting one from the head's indegree. For any fixed graph the mean square of this increment over orientations is bounded by

```math
\sup_{0\le p\le1}\{p\log^2 p+(1-p)\log^2(1-p)\}\lt\infty
```

with zero terms interpreted continuously. Presence has probability c/n. The squared resampling difference is at most twice the sum of both squared deletion differences. The Efron–Stein inequality now gives variance $`O(n)`$. The same reasoning applies to both induced graphs because their residual counts are their actual internal indegrees. Cauchy–Schwarz controls the variance of the difference without independence. Chebyshev gives the required high-probability statement with $`b=a/2`$. This converts mean orientation uncertainty into a guarantee for a single draw.

[Main theorem](results.md) · [Sources](../references/README.md) · [Overview](../README.md)
