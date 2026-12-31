# Following a phase through one excitation

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/),
Cambridge University Press, 2018. Section numbers and page numbers below follow the
author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

## Where to start

- [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (p. 100) explains the effect
  representation for a local measurement.
- [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (p. 125) relates optimal
  binary discrimination to trace norm.
- [§5.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) (p. 250) introduces entropic
  functions for classical distributions.

## From the textbook to the experiment

The two density matrices describe a whole emitted train, averaged over hidden phase
paths. With equal priors the success probability is one half plus one quarter of the
trace norm of their difference. After a common diagonalization, this becomes one half
plus half the total variation of the label laws. The [spectral analysis](../science/spectrum.md)
proves that a single Fourier basis is sufficient in the limit. For the [immediate receiver](../science/immediate.md),
each adaptive measurement instead produces a classical conditional distribution. The
relative entropy comparison there uses natural logarithms.

## Worked example

Take two sites and condition on one excitation. In the basis ordered by its position,
each diagonal entry is $`1/2`$. The second-row, first-column entry is $`(1-\gamma)e^{i\sigma a\gamma}/2`$.
Excitation counting keeps only the diagonal and cannot tell the signs apart. Measuring
in the basis $`(1,\pm i)/\sqrt2`$ exposes the imaginary part. The longer-block Fourier
measurement performs the same kind of interference while resolving a shift that shrinks
with $`\gamma`$.

[Learning map](README.md) · [Full argument](../science/spectrum.md) · [Earlier work](../references/README.md)

## What if the two sources have the same spectrum?

Use Watrous §2.3.1 on a single outcome effect with diagonal entries u,v.
Positivity bounds the squared off-diagonal entry by uv. Dividing its squared
phase amplitude μ(1−μ)uv by (1−μ)u+μv leaves at most μv. Summing over outcomes
gives μ, even if one outcome is nearly dark. Compare this local bound with
the [four-modulation argument](../science/quartets.md). Section 3.1.1 then
converts the trace distance bound on independent runs to a bound on success.
