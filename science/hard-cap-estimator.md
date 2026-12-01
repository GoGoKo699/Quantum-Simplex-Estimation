# Exact simplex estimation with a hard query cap

Given the original reversible source $`U`$, its inverse and known label predicates from the [source model](model.md), this estimator returns a probability vector with exactly the correct mean on the closed three-outcome simplex. Its query budget is deterministic.

## Result

Write $`D_p=\operatorname{diag}(p)-pp^{\mathsf T}`$ for the covariance of one categorical draw. For an integer scale $`T\ge1`$, the ideal estimator satisfies

```math
Z\in\Delta_3,\qquad
\mathbb E Z=p,\qquad
Q<48T,\qquad
\operatorname{Cov}(Z)\preceq\frac{100}{T^2}D_p .
```

Here $`\preceq`$ is positive-semidefinite order, and $`Q`$ counts every call to $`U`$ or $`U^\dagger`$. In the coherent black-box model, an estimator exactly unbiased for all admissible sources and using at most $`N`$ such calls satisfies $`\operatorname{Cov}(Z)\succeq D_p/N^2`$ at each source. The upper bound allows arbitrary source garbage on the complete source registers.

For $`p=(1-s,sq,s(1-q))`$, the trace of $`D_p`$ equals $`2s-s^2[1+q^2+(1-q)^2]`$. The total Euclidean mean-square error therefore has order $`s/N^2`$ as $`s\to0`$ at hard budget $`N`$, uniformly in $`q\in[0,1]`$. A coordinate of probability zero is exactly zero. For the rare-outcome contrast $`w=(0,1-q,-q)`$, the directional factor $`w^{\mathsf T}D_pw=sq(1-q)`$ describes the accuracy of the split at the true $`q`$. The algorithm requires neither parameter.

## Fixed schedule

For $`T<4`$, measure one preparation of the source and return its one-hot label. Otherwise take the largest power of two $`K\le T`$. At each scale $`L=K,K/2,\ldots,4`$, perform four independent rounds. In each round, use three fresh [scalar sine clocks](scalar-clock.md) of size $`M=L-1`$. Clock $`i`$ marks the singleton label $`i`$ and returns $`X_i`$ with

```math
0\le X_i\le1,\qquad
\mathbb E X_i=p_i,\qquad
\operatorname{Var}(X_i)=\kappa_{L-1}p_i(1-p_i),\qquad
\kappa_{L-1}=\frac{L-2}{L}\tan^2\!\frac{\pi}{L}.
```

Each clock uses the original source. Set $`Y=X/3`$ and $`r=1-\mathbf1^{\mathsf T}Y`$ in every round. After the final round, measure one fresh source preparation for label $`I`$ and set $`Z_{\rm end}=e_I`$. Compute the output backwards through the rounds by $`Z=Y+rZ'`$, with $`Z'`$ supplied by the later rounds.

This recurrence averages the label choice and accept/reject coin of a finite Bernoulli race. Conditional on the three clock readouts, $`Y_i`$ is the probability of accepting label $`i`$ and $`r`$ is the probability of continuing. One exact source draw supplies the terminal label. The [Bernoulli race](https://proceedings.mlr.press/v89/schmon19a.html) supplies the accept-and-continue probabilities. The decreasing clock sizes make their variance contributions summable at fixed total query cost.

Each scalar block uses one source preparation and $`L-1`$ controlled Grover steps. Each step uses one $`U^\dagger`$ and one $`U`$ around a controlled known reflection, plus a controlled label reflection. The source pair is counted even when the clock disables the known reflections. The total, including the final draw, is

```math
Q=1+12\sum_{L=K,K/2,\ldots,4}(2L-1)<48K\le48T.
```

All stages have fixed length. Exactness uses ideal gates and exact readouts. The classical output can be encoded by the measured sine-transform indices and the stated arithmetic expression for each coordinate. Known gates, clock operations and output arithmetic are separate from source-query counts.

## Unbiasedness and covariance

Since $`Y\ge0`$, $`r\ge0`$ and $`\mathbf1^{\mathsf T}Y+r=1`$, the update preserves the simplex in every run. Each round is independent of its suffix. With $`\mathbb E Y=p/3`$ and $`\mathbb E r=2/3`$, backward induction from the final categorical draw gives $`\mathbb E Z=p`$.

Fix a real weight vector $`w`$ and write $`\mu=w^{\mathsf T}p`$ and $`\sigma_w^2=w^{\mathsf T}D_p w`$. The round error equals $`B+r\,w^{\mathsf T}(Z'-p)`$, where $`B=\tfrac13\sum_i(w_i-\mu)(X_i-p_i)`$. The suffix is independent and centered, so

```math
\begin{aligned}
\operatorname{Var}(w^{\mathsf T}Z)
&=\operatorname{Var}(B)+\mathbb E r^2\operatorname{Var}(w^{\mathsf T}Z'),\\
\operatorname{Var}(B)
&=\frac{\kappa_{L-1}}9\sum_i p_i(1-p_i)(w_i-\mu)^2
\le\frac{\kappa_{L-1}}9\sigma_w^2 .
\end{aligned}
```

Since $`0\le r\le1`$, $`\mathbb E r^2\le\mathbb E r=\beta=2/3`$. The exact multiplier is $`\mathbb E r^2=\beta^2+\kappa_{L-1}\operatorname{tr}(D_p)/9`$. For $`L\ge4`$, monotonicity of $`\tan(x)/x`$ on $`(0,\pi/4]`$ gives $`\kappa_{L-1}\le16/L^2`$. At level $`j`$, where $`L=K/2^j`$, the four rounds contribute at most

```math
\frac{16\sigma_w^2}{9K^2}
(1+\beta+\beta^2+\beta^3)(4\beta^4)^j .
```

The sum over levels is at most $`(1040/51)\sigma_w^2/K^2`$, using $`4\beta^4=64/81`$. The terminal contribution is at most $`(\beta^4)^{\log_2 K-1}\sigma_w^2\le4\sigma_w^2/K^2`$. Together these give at most $`25\sigma_w^2/K^2\le100\sigma_w^2/T^2`$. The single-draw case also satisfies this bound.

## Black-box lower bound

Fix an admissible source $`U`$ with $`\psi=U|0\rangle`$ and known label projectors $`\Pi_i`$. For a fixed direction $`w`$, define $`H=\sum_i w_i\Pi_i`$. Then $`\mu=\langle\psi|H|\psi\rangle`$ and $`\|(H-\mu)\psi\|^2=\sigma_w^2`$. When $`\sigma_w>0`$, set $`v=(H-\mu)\psi/\sigma_w`$ and consider the unitary path

```math
U_t=\exp\bigl(t[|v\rangle\langle\psi|-|\psi\rangle\langle v|]\bigr)U .
```

This path passes through the actual input oracle at $`t=0`$. Its prepared state has derivative $`v`$ there, so the true mean of $`w`$ has derivative $`2\sigma_w`$. The derivatives of $`U_t`$ and $`U_t^\dagger`$ each have operator norm one.

For a protocol with at most $`N`$ queries on every execution, defer adaptive measurements and pad finished branches with identity slots. This mathematical representation allows coherent choice between $`U_t`$, its inverse and identity within a single slot. Each slot has derivative norm at most one. Differentiating the product of the slots and source-independent operations gives a normalized final state $`\Phi_t`$ with $`\|\dot\Phi_0\|\le N`$. Dilate the output measurement so $`w^{\mathsf T}Z`$ is a fixed observable $`F`$. Exact unbiasedness along the path gives

```math
2\sigma_w
=2\operatorname{Re}\langle\dot\Phi_0,(F-\mu)\Phi_0\rangle
\le 2N\sqrt{\operatorname{Var}_{U}(w^{\mathsf T}Z)} .
```

The inequality proves the covariance lower bound in every direction, with a trivial lower bound when $`\sigma_w=0`$. The path can depend on $`w`$ because it passes through the same $`U`$. The black-box model charges all input dependence to invocations of the source and its inverse. Access to a source description that gives its probabilities for free would change that model.

## Connection to the original estimator

The [conditional-tree estimator](simplex-estimator.md) supplies an expected-work theorem for general label trees with explicit conditional specimens and controlled reflections. The hard-cap construction uses unconditioned singleton tests and an independent categorical draw. Its proof uses the boundedness, exact means and variance identities of the scalar clocks. See the [scalar repository's application note](https://github.com/GoGoKo699/Bounded-Unbiased-Amplitude-Estimation/blob/main/science/simplex-application.md) and the [related-work discussion](../references/related-work.md).
