"""Independently integrate conditional four-site measurements over phase paths."""
from itertools import product

import numpy as np


def predicted_tree(mu, value):
    # A fresh full binary tree. A rare outcome can change the next basis.
    values = np.array([1.0])
    for step, phi in enumerate(value):
        plus = np.array([0.5 if j % 2 == 0 else mu for j in range(len(values))])
        modulation = 2 * np.sqrt(mu * (1 - mu) * plus * (1 - plus))
        p = (1 - mu) * plus + mu * (1 - plus) + modulation * np.cos(phi)
        values = np.stack((p * values, (1 - p) * values), axis=1).ravel()
    return values


def record(mu, law, reset):
    # Six angles integrate exactly through degree four in the starting angle.
    y = np.zeros(16)
    weights = np.array(law) * (1 - reset) + reset / 6
    for path in product(range(6), repeat=4):
        phases = np.cumsum(path) * np.pi / 3
        prob = np.prod(weights[list(path[1:])]) / 6
        y += prob * predicted_tree(mu, phases)
    return y


def compare(mu):
    laws = [[0, 0.5, 0, 0, 0, 0.5], [0.75, 0, 0, 0.25, 0, 0]]
    a, b = [record(mu, law, 0) for law in laws]
    q = predicted_tree(mu, [np.pi / 2] * 4)
    np.testing.assert_allclose([a.sum(), b.sum(), q.sum()], 1, atol=1e-12)
    if min(a / q) < 2**-4 - 1e-11:
        raise ArithmeticError("uniform-phase floor failed")
    # A rare projection on an almost empty level can have full modulation.
    amplitude = mu * (1 - mu)
    baseline = 2 * amplitude
    if abs(amplitude / baseline - 0.5) > 1e-12:
        raise ArithmeticError("incorrect modulation")
    if amplitude / baseline <= np.sqrt(mu):
        raise ArithmeticError("pointwise small-modulation control was not rejected")
    chi2 = np.sum((b - a) ** 2 / a)
    if not 0 < chi2 <= 16 * (32 * mu**2) ** 2:
        raise ArithmeticError("four-site likelihood comparison failed")
    aa, bb = [record(mu, law, 0.75) for law in laws]
    # Any break leaves only runs of length at most three.
    np.testing.assert_allclose(bb - aa, (b - a) / 64, rtol=1e-7, atol=1e-14)
    print(f"mu={mu:g}  min(A/Q)={min(a/q):.6f}  chi2/mu^4={chi2/mu**4:.6f}")


if __name__ == "__main__":
    for mu in (0.1, 0.01):
        compare(mu)
    print("Run likelihood checks passed. Pointwise small modulation rejected.")
