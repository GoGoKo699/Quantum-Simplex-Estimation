# Scientific reading route

An empirical probability vector is valid and unbiased, but its variance decreases inversely with the number of samples. Quantum mean estimation improves the precision exponent. This account asks whether the returned random vector can retain exact nonnegativity, normalization and unbiasedness at that quantum rate.

Read [the hard-cap estimator](hard-cap-estimator.md) for three outcomes and the matching pointwise covariance lower bound. For the conditional-tree route, read [the model and exact theorem](model.md), then [the probability tree](simplex-estimator.md). The tree's two ingredients are [the inherited bounded scalar clock](scalar-clock.md) and [paid exact conditional reflection](conditional-reflection.md). The proof pays for every rare conditional branch using a clock chosen from its random estimated mass.

| Question | Authoritative account |
| --- | --- |
| Which source, garbage, outputs and costs are allowed? | [Model](model.md) |
| How can three outcomes retain exactness under a hard cap? | [Hard-cap estimator](hard-cap-estimator.md) |
| How do the split weights preserve the simplex and exact means? | [Tree estimator](simplex-estimator.md) |
| What scalar measurement has the required moments? | [Scalar clock](scalar-clock.md) |
| How is a conditional reflection implemented without a free conditional inverse? | [Conditional reflection](conditional-reflection.md) |
| How is the conditional tree capped under approximate gates and rounding? | [Precision and resources](precision-and-resources.md) |
| Which fixed-alphabet precision exponents are matched? | [Lower bounds](lower-bounds.md) |
| How do valid convex estimates and fresh stochastic matrices compose? | [Convex composition](convex-composition.md) |
| What is inherited and what is added? | [Related work](../references/related-work.md) |
| Which finite laws and circuits were checked? | [Verification](../verification/README.md) |

Both exact guarantees use ideal gates and readouts. The conditional-tree implementation separately bounds the bias from capping, gate synthesis and rounding.
