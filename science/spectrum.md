# Reading the sign of a weak drift

A source emits one qubit per slot in the pure state

```math
\sqrt{1-\mu}\,|0\rangle+\sqrt\mu\,e^{i\phi_t}|1\rangle .
```

The states form a product conditional on the path. The first phase is uniform on the
circle. At each step, independently, a reset with probability $`\gamma`$ replaces the
phase by a fresh uniform angle. Otherwise the phase advances by $`\sigma a\gamma`$ radians,
where $`a\gt 0`$ is fixed and known and $`\sigma=\pm1`$ has equal priors. The path and
reset times are hidden. The receiver knows $`\mu,\gamma,a`$ and can use a laboratory
phase reference but receives no pilot states.

Take $`\gamma\to0`$ and $`\mu/\gamma\to0`$. The mean excitation per coherence interval
tends to zero. When $`n\mu\to\lambda\in(0,\infty)`$, the optimal joint decision probability
converges to the optimum in the following classical experiment.

1. Draw $`K`$ from a Poisson law of mean $`\lambda`$.
2. Conditional on $`K`$, observe $`K`$ independent real samples with density
   $`f_\sigma(z)=1/[\pi(1+(z-\sigma a)^2)]`$.
3. Report the larger likelihood, guessing fairly on ties.

Explicitly, if $`\mathrm{TV}`$ is half the integrated absolute difference of two laws, the limit is

```math
\frac12+\frac12 e^{-\lambda}
\sum_{k\ge1}\frac{\lambda^k}{k!}
\mathrm{TV}(f_+^{\otimes k},f_-^{\otimes k}).
```

The optimal joint slot count at any fixed error in $`(0,1/2)`$ is $`\Theta_a(1/\mu)`$,
with constants also depending on the error. [Adaptive single-site measurements](immediate.md)
instead require $`\Theta_a(\gamma/\mu^2)`$ slots. The comparison charges every slot
in a single train. No input optimization is allowed.

## Removing correlations between blocks

Set $`R=\gamma/\mu`$. Take blocks of length $`L=\lfloor\sqrt R/\gamma\rfloor`$ separated
by gaps of $`g=\lceil 3\ln R/\gamma\rceil`$. The number of blocks is $`O(\sqrt R)`$
and $`L\mu\to0`$. Replace the gaps and the final incomplete block by fixed ground states.
If $`G`$ sites are replaced, the trace distance cost is at most $`\sqrt{1-(1-\mu)^G}\le\sqrt{\mu G}=o(1)`$.
This follows for each conditional pure product and then by convexity. A gap with no
reset has probability at most $`R^{-3}`$. Conditioned on a reset in each gap, the retained
blocks are independent with uniform starting phases. The union bound thus incurs an
additional $`o(1)`$ trace distance. This establishes an approximation to the full input,
including a converse for receivers that could have used the gaps.

Within each independent block the uniform phase makes the density operator diagonal
in **total excitation number**. Discarding blocks with two or more excitations by replacing
them with vacuum changes the whole state by at most $`O(nL\mu^2)=o(1)`$ in trace distance.
The single-excitation probability is $`L\mu(1-\mu)^{L-1}`$ and the conditional density
matrix is $`T/L`$, where for $`0\le j,k\lt L`$,

```math
\begin{aligned}
T_{jk}&=q^{|j-k|}e^{i\theta(j-k)},\\
q&=1-\gamma,\quad \theta=\sigma a\gamma .
\end{aligned}
```

This coherence equals the no-reset probability times the accumulated phase factor. The
number of single-excitation blocks tends in total variation to Poisson of mean $`\lambda`$
by the binomial limit. Their locations given the count carry no sign information.

## Why a Fourier measurement is optimal in the limit

Periodize the correlation by summing $`q^{|j-k+\ell L|}e^{i\theta(j-k+\ell L)}`$ over
all integers $`\ell`$, obtaining $`C`$. Its eigenvectors are the discrete Fourier modes,
independent of the sign, and the eigenvalues at $`\omega=2\pi k/L`$ are

```math
b_\theta(\omega)=\frac{1-q^2}{1-2q\cos(\omega-\theta)+q^2}.
```

For the trace-norm error write $`z=q e^{i\theta}`$. The sum over positive $`\ell`$ has
entries $`z^{j+1}z^{L-1-k}/(1-z^L)`$. This is rank one, of trace norm bounded by $`1/[(1-q^2)(1-q^L)]`$.
Negative $`\ell`$ give its adjoint. Thus $`\|T-C\|_1/L=O(1/(L\gamma))=o(1)`$, since
$`L\gamma\to\infty`$. Replacing $`T/L`$ by $`C/\mathrm{Tr}C`$ adds at most twice this
bound. Telescoping over the bounded expected excitation count shows that the two joint
hypotheses are simultaneously close to commuting states. This proves optimality of counting
excitations and measuring Fourier labels in each occupied block.

Represent each frequency in $`[-\pi,\pi)`$ and scale it by $`1/\gamma`$. Spread the
probability of each scaled grid point uniformly over its cell of width $`2\pi/(L\gamma)`$.
This preserves total variation for the pair because the cell identifies its label. On
each fixed real argument the density tends to $`f_\sigma`$, by $`\mathrm{Tr} C/L\to1`$
and the Taylor expansion of the cosine. All are probability densities, so convergence
holds in $`L^1`$ by Scheffé's lemma. For a fixed count it also holds for the product
laws. Truncating the Poisson tail proves the asserted limit.

At $`n\mu=o(1)`$ both hypotheses tend to vacuum. At sufficiently large fixed $`\lambda`$
the signs of the Cauchy samples alone achieve any prescribed positive error, since $`\Pr_\sigma(Z\gt 0)=1/2+\sigma\arctan(a)/\pi`$.
This proves the joint order. The argument does not cover a finite nonzero limit of $`\mu/\gamma`$.

[Immediate readout](immediate.md) · [Related work](../references/related-work.md) ·
[Checks](../verification/check.py)
