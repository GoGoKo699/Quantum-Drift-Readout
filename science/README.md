# Reading the sign of a drifting phase

The two hypotheses have the same single-site state and the same excitation counts. Their
difference is the phase of temporal coherence. The comparison uses all consecutive emissions
of one train, including any slots that a receiver ignores.

## Proof route

1. [The joint spectral experiment](spectrum.md) — Replace gaps at a controlled cost
   and show that a common Fourier basis attains the limiting decision probability.
2. [The adaptive one-site bound](immediate.md) — Bound the phase prediction for every
   adaptive detector and give an equatorial measurement that attains the order.

## Scope

The phase path is hidden and the pure qubit train is supplied. A laboratory phase reference
is allowed. The coherence length diverges and the excitation per coherence length tends
to zero. The result leaves the regime of a finite positive excitation per coherence
interval open.

[Worked example](../learning/bridge.md) · [Earlier work](../references/README.md) ·
[Finite checks](../verification/README.md) · [Overview](../README.md)

## What if the two sources have the same spectrum?

For the [matched-spectrum experiment](quartets.md), fix the reset probability at 3/4. The one-excitation state carries no signal. Revealing reset times bounds how fast even rare informative outcomes can accumulate.
