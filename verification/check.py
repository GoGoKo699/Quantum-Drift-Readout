"""Cross-check the one-excitation law by averaging exact paths. Requires NumPy."""
from itertools import product
from math import atan, pi
import numpy as np


def enumeration(n,gamma,theta,mu):
    # Three equally spaced phases have zero mean. They reproduce the
    # continuous law exactly on the single-excitation sector.
    phases = [0,2*pi/3,4*pi/3]
    rho = np.zeros((n,n),complex)
    for path in product(range(4),repeat=n-1):
        wt = 1.
        z = [0.]
        for step in path:
            z.append(z[-1]+theta if step==0 else phases[step-1])
            wt *= (1-gamma if step==0 else gamma/3)
        amplitudes = np.sqrt(mu*(1-mu)**(n-1))*np.exp(1j*np.array(z))
        rho += wt*np.outer(amplitudes,amplitudes.conj())
    return rho/np.trace(rho)


n,gamma,theta,mu = 6,.22,.34,.01
d = np.subtract.outer(np.arange(n),np.arange(n))
rho = enumeration(n,gamma,theta,mu)
target = (1-gamma)**abs(d)*np.exp(1j*theta*d)/n
np.testing.assert_allclose(rho,target,atol=1e-12)
assert np.linalg.norm(rho-target.conj())>.1
np.testing.assert_allclose(np.diag(rho),np.diag(target.conj()))
for n,gamma in [(256,.1),(1024,.05),(4096,.025)]:
    grid = 2*pi*np.fft.fftfreq(n)
    q = 1-gamma
    def spectral(theta):
        b = (1-q*q)/((1-q)**2+4*q*np.sin((grid-theta)/2)**2)
        return b/b.sum()
    tv = .5*np.sum(abs(spectral(gamma)-spectral(-gamma)))
    print("single-excitation spectral TV",n,round(tv,6))
assert abs(tv-2*atan(1)/pi)<.02
print("signed phase verified, conjugated variant rejected")
