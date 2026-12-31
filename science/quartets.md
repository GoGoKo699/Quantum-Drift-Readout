# When one excitation carries no information

Two sources have identical one-excitation spectra on every interval. A detector that
can interfere four successive arrivals still needs far fewer samples than one that
consumes each qubit immediately.

## Two phase laws

Take the [pure conditional qubit](spectrum.md) with excitation probability μ and
a uniform initial phase. An equal-prior bit selects one law for the entire train.
At each independent step reset the phase uniformly with probability 3/4. Otherwise
add a fair ±π/3 under A, or add zero with probability 3/4 and π with probability 1/4
under B. The path and reset coins are hidden. Count every supplied qubit. The receiver
knows μ and the laws and must guess on every run.

For any fixed positive error below one half, as μ tends to zero, the minimum lengths are

```math
N_{\mathrm{joint}}=\Theta(\mu^{-2}),\qquad
N_{\mathrm{immediate}}=\Theta(\mu^{-4}).
```

Joint measurement is unrestricted. Immediate measurement allows arbitrary single-qubit
POVMs with fresh auxiliaries, unlimited classical memory and feedback. No quantum
system persists. These fixed laws differ from the slow signed drift in the
[spectral limit](spectrum.md).

The [quartet calculation](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/main/science/quartets.md)
derives both receivers. The first Fourier coefficient is 1/8 for either step law.
The second is −1/8 versus 1/4. On a quartet the coherence between 0011 and 1100
changes by 3μ²(1−μ)²/512. Their symmetric and antisymmetric superpositions together
occur with probability 2μ²(1−μ)². Their relative frequencies differ by a constant.
A separate equatorial parity test has the same mean separation but order-one variance.
Both tests use independent quartet scores. Here we prove that longer measurements and
adaptive choices cannot improve either sample order.

## What if the receiver knows all reset times?

Give the receiver every reset coin in advance, keeping the phases hidden. The coins
are independent of the bit. Within each resulting run the first phase is uniform
and independent of the other runs. The residual steps have common first harmonic
1/2. Even with this extra information both lower bounds hold.

In a run of length L the uniform starting phase eliminates cross terms between
different excitation numbers. The vacuum is common and the normalized one-excitation
matrix has entries 2^(−|i−j|)/L in both models. Excitation count is binomial with
parameters L and μ. The trace distance is therefore at most the probability of at
least two excitations, bounded by L(L−1)μ²/2. Telescope over the product of runs.
For n arrivals the expected total number of within-run pairs, is at most
n times the sum of 4^(−d) over positive distances d, hence at most n/3. The joint
trace distance is at most nμ²/3, including the flags. By binary discrimination
a fixed advantage needs order μ⁻² slots or more.

## An adaptive readout can have nearly dark outcomes

Condition on the flags, the transcript before a run and any independent random seed.
Use as reference Q the same decision tree on independent diagonal qubits with
populations 1−μ and μ. At one node let E be the effect density of its observed
outcome relative to the trace measure. Write

```math
q=(1-\mu)E_{00}+\mu E_{11},\qquad
z=\sqrt{\mu(1-\mu)}E_{01}/q .
```

Omit zero effects. The density at phase φ divided by q is
1 + 2 Re(z exp(iφ)). Positivity gives |z| ≤ 1/2. The
[diagonal comparison](immediate.md) also gives a stronger average bound. Indeed
q |z|² ≤ μ E₁₁, so the conditional mean of |z|² under Q is at most μ at every node.
This holds even if rare outcomes have order-one modulation.

For a fixed transcript, multiply those ratios and average over the run phases to
obtain the likelihoods F_A and F_B relative to Q. The chosen effects now refer to
this same transcript under either model. Terms using fewer than four modulations
cancel in the difference. Odd degrees average to zero and pairs see only the common
first harmonic. Each degree-j term uses j distinct sites. Its norm in L²(Q) before
phase averaging is at most (2√μ)^j by conditioning backwards on the last selected
outcome. Triangle inequalities over subsets and both laws give, for L ≥ 4,

```math
\|F_B-F_A\|_2
\le 2\binom{L}{4}(2\sqrt\mu)^4(1+2\sqrt\mu)^{L-4}.
```

The right side counts a chosen four of the selected sites at least once. Shorter
runs agree exactly.

## A lower bound on the denominator

We need a comparison with the actual law A. Fix the increments, writing the phases
as θ plus known offsets. Absorb the offsets into the z values. Each factor has the form

```math
1+2\mathrm{Re}(z e^{i\theta})=a\left|1+(z/a)e^{i\theta}\right|^2,
\qquad a=(1+\sqrt{1-4|z|^2})/2.
```

The product inside the squared modulus is a polynomial with constant term one.
Its uniform angular mean square is at least one by orthogonality. Every a is at
least 1/2. Thus F_A ≥ 2^(−L) even after averaging increments, with no lower bound
on the probabilities of individual outcomes.

The relative entropy of the run transcript under B against A is at most its
chi-squared divergence, the Q integral of (F_B−F_A)²/F_A. For μ ≤ 1/100 this is
at most a constant times μ⁴ L⁸ (2.88)^L by the two bounds above. Given any run
start, its length has probability at most 4^(1−L) of equalling L, including for
the final truncated run. The resulting series converges. The relative entropy
chain rule sums the conditional bounds over runs, since the earlier transcript
was arbitrary. Averaging the common flag law gives total relative entropy O(nμ⁴).
Pinsker's inequality now forces order μ⁻⁴ slots for fixed advantage.

This argument uses the specified reset probability. It gives no optimal constants
or bound for a receiver allowed to store qubits.

[Verification](../verification/README.md) · [Learning map](../learning/README.md)
