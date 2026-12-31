# Learning map

Twelve background milestones build the signal, measurement and decision models. Eighteen
further milestones derive the limiting joint experiment and the matching order for immediate
readout.

The [textbook bridge](bridge.md) identifies the relevant sections of Watrous and works
through an example. Each entry names its earlier dependencies and the part of the proof
it helps explain.

## Background and preliminaries

### M01 · What is weak about one emission?

Relate the amplitudes of the pure conditional qubit to its small excitation probability.

Prerequisites — None · [The joint spectral experiment](../science/spectrum.md)

### M02 · What does a reset erase?

Distinguish a fresh uniform phase from the known size and unknown sign of the usual advance.

Prerequisites — M01 · [The joint spectral experiment](../science/spectrum.md)

### M03 · Why is a single slot uninformative?

Average over its uniform phase and identify the identical diagonal density matrices.

Prerequisites — M02 · [Textbook bridge](bridge.md)

### M04 · Why do direct counts fail for the whole train?

Condition on the phase path to see that every count distribution is independent of the sign.

Prerequisites — M01, M03 · [The joint spectral experiment](../science/spectrum.md)

### M05 · What information survives between two emissions?

Compute the first harmonic after a given lag by requiring no reset in that interval.

Prerequisites — M02 · [Textbook bridge](bridge.md)

### M06 · How can interference reveal a direction?

Read the imaginary part of a two-site coherence in a complex superposition basis.

Prerequisites — M03, M05 · [Textbook bridge](bridge.md)

### M07 · How is the best binary test quantified?

Convert a trace-norm difference into success probability at equal priors.

Prerequisites — M03 · [Textbook bridge](bridge.md)

### M08 · What if the two hypotheses commute?

Reduce their optimal test to total variation between classical label laws.

Prerequisites — M07 · [Textbook bridge](bridge.md)

### M09 · How does an immediate receiver adapt?

Separate classical feedback from retaining a coherent register across slots.

Prerequisites — M01, M03 · [The adaptive one-site bound](../science/immediate.md)

### M10 · Why compare to a reference distribution?

Use relative entropy to control distinguishability from a common classical transcript.

Prerequisites — M07, M09 · [Textbook bridge](bridge.md)

### M11 · What sets the coherence interval?

Use the reciprocal reset probability to count typical slots and expected excitations between resets.

Prerequisites — M02, M05 · [The joint spectral experiment](../science/spectrum.md)

### M12 · Which scales create the two readout problems?

Combine sparse excitation, long coherence and a shrinking signed advance into one fixed-error test.

Prerequisites — M06, M08, M09, M10, M11 · [The joint spectral experiment](../science/spectrum.md)

## Narrative and innovation

### M13 · How can a block be both long and nearly empty?

Choose a length much larger than the coherence interval but much smaller than the inverse
excitation probability.

Prerequisites — M11, M12 · [The joint spectral experiment](../science/spectrum.md)

### M14 · What might be lost in separating blocks?

Compare the complete input to a state with gaps replaced by vacuum by bounding the expected
removed excitations.

Prerequisites — M07, M13 · [The joint spectral experiment](../science/spectrum.md)

### M15 · When are retained blocks independent?

Use the probability of a missed reset to bound the distance to a product of stationary blocks.

Prerequisites — M02, M14 · [The joint spectral experiment](../science/spectrum.md)

### M16 · Why can excitation number be read first?

Average the common initial phase and see the block decomposition by number.

Prerequisites — M03, M15 · [The joint spectral experiment](../science/spectrum.md)

### M17 · Why are two or more excitations negligible?

Sum the binomial double-event bound over all retained blocks.

Prerequisites — M13, M16 · [The joint spectral experiment](../science/spectrum.md)

### M18 · Which random count survives?

Show that the number of occupied blocks tends to a Poisson law and the positions reveal no sign.

Prerequisites — M15, M17 · [The joint spectral experiment](../science/spectrum.md)

### M19 · What does the one-excitation state encode?

Use the temporal first harmonic to derive its Toeplitz matrix and the phase of its off-diagonal entries.

Prerequisites — M05, M16 · [The joint spectral experiment](../science/spectrum.md)

### M20 · Why replace that matrix by a circulant?

Resolve the two boundary corrections into rank-one matrices and bound their normalized trace norm.

Prerequisites — M07, M19 · [The joint spectral experiment](../science/spectrum.md)

### M21 · How does one Fourier measurement work for both signs?

Diagonalize the periodized matrices and use the bounded expected number of occupied
blocks to control the full test.

Prerequisites — M08, M18, M20 · [The joint spectral experiment](../science/spectrum.md)

### M22 · Why is the rescaled spectral density Cauchy?

Compare the shrinking frequency grid to the peak width and pass from pointwise convergence
to density convergence.

Prerequisites — M21 · [The joint spectral experiment](../science/spectrum.md)

### M23 · When does the joint test attain fixed error?

Combine the limiting count law, opposite Cauchy shifts and the near-vacuum obstruction.

Prerequisites — M18, M22 · [The joint spectral experiment](../science/spectrum.md)

### M24 · What must an adaptive receiver predict?

Identify the first phase moment of its posterior as the coefficient controlling a future
local observation.

Prerequisites — M05, M09 · [The adaptive one-site bound](../science/immediate.md)

### M25 · Could a rare local click reveal too much?

Use square-root likelihoods to control the mean squared posterior change without dividing
by a small probability unchecked.

Prerequisites — M10, M24 · [The adaptive one-site bound](../science/immediate.md)

### M26 · How much phase knowledge persists?

Iterate the contraction due to resets with the mean-square contribution of each measurement.

Prerequisites — M02, M25 · [The adaptive one-site bound](../science/immediate.md)

### M27 · What forces the classical transcript to be long?

Compare each conditional law to the diagonal input and add its relative entropy cost
across the adaptive record.

Prerequisites — M10, M26 · [The adaptive one-site bound](../science/immediate.md)

### M28 · Which immediate measurement extracts the lag signal?

Use equatorial outcomes to estimate the imaginary correlation between two halves of a group.

Prerequisites — M06, M24 · [The adaptive one-site bound](../science/immediate.md)

### M29 · Why can those scores be averaged?

Cancel the initial phase, isolate disjoint increments and bound the second moment even
for a growing group.

Prerequisites — M11, M28 · [The adaptive one-site bound](../science/immediate.md)

### M30 · What is the price of losing coherent access?

Compare the joint and immediate slot orders and identify the assumed vanishing ratio
of excitation to reset rate.

Prerequisites — M23, M27, M29 · [The adaptive one-site bound](../science/immediate.md)

Use M05 and M27 to check why matching the first harmonic removes every single-excitation signal. In the [new experiment](../science/quartets.md), count the pairs of excitations between resets and explain the resulting sample lower bound.

[Proof route](../science/README.md) · [Main page](../README.md)
