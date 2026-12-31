# Checking the signed spectral shift

Run the [check script](check.py) from the repository root. Use Python 3.11 through 3.13
with the pinned NumPy release, or an existing compatible NumPy installation. Keep Python
assertions enabled.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Independent calculation

For six slots the script enumerates all paths of a discrete reset model. The three reset
phases have vanishing first harmonic, so their one-excitation density matrix matches
the continuous model exactly. Conjugating the off-diagonal elements leaves the counts
unchanged but reverses the sign. The second calculation compares the two discrete Fourier
densities for drift parameter one.

## Expected output

```text
single-excitation spectral TV 256 0.480755
single-excitation spectral TV 1024 0.491211
single-excitation spectral TV 4096 0.495813
signed phase verified, conjugated variant rejected
```

At unit drift parameter the limiting one-sample total variation is 1/2. The finite grid
checks only this distance. The trace-norm approximation, count limit and lower bound
for adaptive measurements are analytic arguments.

[Scientific overview](../science/README.md) · [Learning map](../learning/README.md)
· [Main page](../README.md)

## Two hidden phase laws near vacuum

Run the [quartet checks](check_quartets.py) with `python3 verification/check_quartets.py`.
For excitation probabilities 0.1 and 0.01 the script integrates an adaptive tree on
four sites using six equally spaced phases. Every harmonic required in any one
independent angle has absolute order at most four, so the grid suffices. It checks
the likelihood floor, the chi-squared bound and the weight 1/64 of unbroken runs.
A nearly dark outcome disproves a pointwise square-root bound on the modulation.
The [general argument](../science/quartets.md) uses conditional mean squares.
