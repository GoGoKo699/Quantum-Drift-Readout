# Reading the sign of a drifting phase

**A weak qubit source drifts clockwise or counterclockwise until unpredictable resets
hide its phase. How many slots reveal the direction?**

A joint measurement can decide with a constant expected number of excitations. Measuring
each qubit as it arrives costs a diverging factor, even with unlimited classical memory
and feedback to the detector.

Each conditional qubit is pure with excitation probability $`\mu`$. The phase starts
uniformly, resets to a fresh uniform angle with probability $`\gamma`$ each step and
otherwise advances by $`\pm a\gamma`$, with fixed known $`a\gt 0`$. For equal prior
probabilities and fixed target error strictly between zero and one half, as $`\gamma\to0`$
and $`\mu/\gamma\to0`$,

| Receiver | Slots required |
|---|---:|
| Joint | $`\Theta(1/\mu)`$ |
| Immediate, adaptively chosen single-qubit measurements | $`\Theta(\gamma/\mu^2)`$ |

When $`n\mu\to\lambda`$, the joint optimum has an explicit limit. Draw a Poisson number
of observations with mean $`\lambda`$. Each observation has a unit-scale Cauchy law
centered at $`+a`$ or $`-a`$ according to the drift. Compare the two likelihoods.

## How the result works

A block can span many coherence intervals and still have a very low probability of two
excitations. Conditioned on one excitation, the relative amplitudes encode a narrow
spectral peak. A Fourier measurement reveals its shift. Immediate measurements see the
hidden phase only through a weak prediction based on earlier outcomes. A uniform bound
on the posterior update keeps even rare informative outcomes within the local cost law.

## Reading routes

- [Scientific overview](science/README.md) and [principal result](science/spectrum.md)
- [The adaptive one-site bound](science/immediate.md)
- [Learning map](learning/README.md) and [worked example](learning/bridge.md)
- [Earlier work](references/README.md) and [bibliography](references/bibliography.md)
- [Question index](llms.txt)

## Reproduce the checks

Use Python 3.11 through 3.13 with the pinned NumPy release, or an existing compatible NumPy installation.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
python3 verification/check_quartets.py
```

A finite path enumeration tests the sign of the coherence and a separate grid calculation
approaches the one-sample Cauchy distance. See the [verification guide](verification/README.md)
for the expected results and scope.

## What if the two sources have the same spectrum?

For a separate pair of phase laws with identical first harmonics, the weak pure
qubits first distinguish the laws in a two-excitation sector. At fixed error the
optimal joint cost is of order μ⁻² slots, versus μ⁻⁴ for immediate adaptive readout.
The [run bounds](science/quartets.md) control rare measurement outcomes.
[Quantum-Phase-Noise-Readout](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout)
constructs the two quartet tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
