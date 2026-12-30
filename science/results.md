# Counting orientations after phase loss

Let G be a known simple random graph on n vertices with independent edge probability c/n for fixed positive c. Divide vertices in advance into two parts differing in size by at most one. An edge has two private modes, one at each end, in the state $`(|10\rangle+|01\rangle)/\sqrt2`$. Take their product. Independently at each vertex average a common uniform phase over all incident modes. Only then may each bank act jointly on its own vertices. The banks have classical communication, local ancillas and no additional shared entanglement.

**Threshold.** For $`c\gt2`$ there is an $`\alpha(c)\gt0`$ and a heralded protocol returning $`\lfloor\alpha n\rfloor`$ perfect Bell pairs with probability tending to one. For $`c\le2`$ that probability tends to zero for any positive α and any local protocol. Probability includes graph and instrument outcomes. The output can be encoded in neutral registers.

## Schmidt coefficients from edge records

Orient each edge toward the occupied end. In the classical counting model O denotes independent fair orientations and D the indegree vector. Averaging phases removes exactly the terms between different D values. Measuring each vertex number therefore reveals a sector without disturbing it. Its state is the uniform coherent sum over the set $`F_G(D)`$ of compatible orientations. Its sampling probability is $`|F_G(D)|/2^{|E(G)|}`$.

Let Z give the orientations of edges crossing between banks. Each bank sees an orthogonal occupation pattern for every distinct Z, including the local vacuum at an edge end. Once Z is fixed, the internal orientations split into independent constraints on induced graphs A and B with residual indegrees $`D_A,D_B`$. Thus the normalized internal sums on each side give Schmidt vectors and the squared Schmidt weights are

```math
p_z=\frac{|F_A(D_A)|\,|F_B(D_B)|}{|F_G(D)|}.
```

Use base-two logarithms. Sampling a Schmidt index according to those weights is equivalent to sampling O and remembering Z. The information $`I=-\log p_Z`$ is a difference of three log counts. In particular its mean is $`H(Z\mid D,G)`$.

## Why two is necessary

Two orientations in a sector differ on an Eulerian directed subgraph of either orientation. Indeed incoming and outgoing reversed counts agree at every vertex. Every variable edge therefore belongs to a directed cycle in the sampled orientation, since balanced arcs decompose into cycles. With r such edges the Schmidt rank is at most $`2^r`$. The expected sum of directed cycle lengths bounds the expected r by

```math
\sum_{k=3}^n (n)_k(c/(2n))^k,
```

where the falling factorial counts ordered vertices and division by k for cyclic starts cancels the length. For $`c\le2`$ this is $`O(\sqrt n)`$ by bounding the falling-factorial ratio by $`\exp[-k(k-1)/(2n)]`$. Markov's inequality gives sublinear r with high probability. Product Kraus operators cannot increase pure-state Schmidt rank, even conditionally. An exact pure output from a mixture must be the same pure output on every contributing component. Thus even supplying D for free cannot rescue linear yield.

## Conversion above the threshold

The [entropy argument](analysis.md) proves that for some $`b\gt0`$, $`I\ge bn`$ with high probability. In each sector project locally onto labels with $`p_z\le 2^{-bn}`$ without resolving z. Their total weight tends to one in probability by averaging the rejected weight. Abort on sectors with weight below one half. Otherwise the accepted normalized weights are at most $`2^{1-bn}`$. The sorted weight vector is majorized by a uniform vector on $`2^{\lfloor bn/2\rfloor}`$ positions for sufficiently large n. Deterministic pure-state conversion by local operations and classical communication now gives the claimed pairs. All probabilities and Schmidt vectors may be found by exhaustive enumeration. No efficient counting or passive-optics implementation is assumed.

[From directed cycles to usable entropy](analysis.md) · [Sources](../references/README.md) · [Overview](../README.md)
