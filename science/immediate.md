# The cost of measuring each slot immediately

In the [weak drift experiment](spectrum.md), let the receiver consume each qubit on
arrival by any POVM chosen from its classical history, with unrestricted classical memory
and no persistent quantum system. We prove the fixed-error slot count $`\Theta_a(\gamma/\mu^2)`$.

## A bound that includes rare outcomes

Work under either sign. At a fixed past record let $`\pi`$ be the predicted phase law
and let $`m=\int e^{i\phi}\,d\pi`$ be its first moment. For the chosen one-site measurement
let $`\ell_\phi`$ denote the outcome density conditional on the phase, $`q=\int\ell_\phi\,d\pi`$
its predicted density and $`q_0`$ the density of the diagonal qubit of populations $`1-\mu,\mu`$.
All densities can be taken relative to the trace measure of the POVM. Zero denominators
are omitted on their null sets.

Let $`m'`$ be the posterior first moment. Since
$`q(m'-m)=\int (e^{i\phi}-m)(\ell_\phi-q)\,d\pi`$, factoring the difference of densities
into the difference and sum of their square roots and applying Cauchy–Schwarz in the
phase gives

```math
\begin{aligned}
&\int q|m'-m|^2\\
&\le16\int \left[\int(\sqrt{\ell_\phi}-\sqrt q)^2\right]d\pi(\phi).
\end{aligned}
```

Here the inner integrals are over the outcome. The squared Hellinger expression is convex
in its second density. For any two phases the integrated squared root difference is
bounded by the squared norm difference of their pure vectors, at most $`4\mu`$, by applying
the reverse triangle inequality to each square-root effect and integrating. Thus the
expected squared posterior displacement is at most $`64\mu`$ uniformly, even for a rare
outcome almost identifying the phase.

The conditional mean of $`m'`$ is $`m`$. The next prediction is $`(1-\gamma)e^{i\sigma a\gamma}m'`$.
Iterating from zero yields $`\mathbb E|m|^2\le64\mu/\gamma`$ at all slots. For each
effect density $`E`$, positivity gives $`|E_{01}|^2\le E_{00}E_{11}`$ and

```math
|q-q_0|\le2\sqrt{\mu(1-\mu)}|m|\,|E_{01}|.
```

Using $`q_0\ge(1-\mu)E_{00}`$ and integrating $`E_{11}`$ yields $`D(q\|q_0)\le\int(q-q_0)^2/q_0\le4\mu |m|^2`$
with natural logarithms. Compare the entire adaptive transcript to the **same** strategy
on independent diagonal inputs. The relative entropy chain rule bounds each sign's divergence
to that common transcript by $`256 n\mu^2/\gamma`$. Pinsker's inequality and the triangle
inequality now imply the claimed lower bound on slots. This argument needs no regularity
of the adaptive measurements.

## An immediate receiver

On each qubit use the equatorial POVM with density

```math
\begin{pmatrix}1&e^{-i\alpha}\\e^{i\alpha}&1\end{pmatrix}
```

against uniform angle measure. Record $`Z=e^{i\alpha}`$, so $`\mathbb E[Z\mid\phi]=\sqrt{\mu(1-\mu)}\,e^{i\phi}`$.
Take disjoint groups of $`2m_0`$ consecutive slots with $`m_0=\lfloor c/\gamma\rfloor`$,
choosing a fixed $`c\gt 0`$ with $`2ac\lt \pi/2`$. In each group average the imaginary
products using

```math
Y=\frac1{m_0}\Im\left[\left(\sum_{j\le m_0}\overline Z_j\right)
\left(\sum_{m_0\lt k\le2m_0} Z_k\right)\right].
```

Its mean has sign $`\sigma`$ and magnitude at least $`c_a\mu m_0`$. Each term contributes
$`\sigma\mu(1-\mu)(1-\gamma)^{k-j}\sin(a\gamma(k-j))`$ before division. A fixed fraction
of pairs have separation between $`m_0/2`$ and $`3m_0/2`$, where this factor apart from
$`\mu`$ stays bounded away from zero. All other terms have the same sign.

Conditional on the phases, the halves are independent and each sum has conditional second
moment bounded by $`m_0+\mu m_0^2`$. Thus $`\mathbb E Y^2\le(1+\mu m_0)^2=O(1)`$. The
group scores are independent. Indeed phase increments can be sampled independently,
with a uniform increment for a reset. Each outcome is its phase times an independent
unit complex noise by covariance. The initial group phase cancels from $`Y`$. Therefore
the sign of a sum of order $`1/(\mu m_0)^2`$ scores achieves fixed error by Chebyshev's
inequality. Multiplying by the group size gives the claimed slot count.

[Joint receiver](spectrum.md) · [Related work](../references/related-work.md)
