# Learning route

The scientific question is how to estimate several outcome probabilities with quantum precision while returning a valid probability vector in every run. The construction joins a scalar sine-clock estimator, paid reflections about conditional states, and a probability tree whose random node weights determine its work.

The hard-cap route uses **Lin Lin, *Lecture Notes on Quantum Algorithms for Scientific Computation*, March 3, 2022**, the common source for the link to the bounded scalar clock. Start at the [fixed-budget bridge](anchor-bridge.md#5-a-fixed-budget-route). The conditional-tree route uses **Andrew M. Childs, *Lecture Notes on Quantum Algorithms*, 17 April 2025**, with [selective readings and a worked example](anchor-bridge.md).

The [30-milestone map](milestones.md) has twelve background milestones and eighteen narrative milestones. The first phase connects source circuits, reflections, phase information and charged queries. The second builds the conditional operation and random-mass tree into the theorem, then connects it to convex constraints, stochastic evolution and implementation limits. These are common understanding targets for the project; they do not record an individual reader's assessment or progress.

| Starting point | Route |
|---|---|
| A concrete first encounter | [Worked example](anchor-bridge.md#3-a-complete-three-outcome-example) |
| The prerequisite-to-result connection | [Selective readings and notation](anchor-bridge.md#1-selective-readings) |
| The complete understanding map | [Milestones M01–M30](milestones.md) |
| The formal theorem and assumptions | [Scientific model](../science/model.md) |
| The proofs without the learning route | [Science index](../science/README.md) |
| What the finite checks establish | [Verification guide](../verification/README.md) |

The three-outcome route gives exact ideal estimation under a hard cap. The conditional-tree route gives the general finite-alphabet result in expected work and handles synthesis and truncation separately. See [fresh and reused stochastic tables](../science/convex-composition.md#5-why-one-random-table-cannot-be-reused-without-analysis) for the role of independence in downstream uses.
