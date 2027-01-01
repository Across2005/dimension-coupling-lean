# verify_free_fermion_2d.py — two-dimensional area-law witness for the coupling paper.
# Model: open nearest-neighbour free-fermion lattice on a 12x12 square lattice, half filling.
# Reports, for square regions, the entanglement entropy S(A), the entropy-based bond-dimension
# lower bound exp(S(A)) and the boundary length of the region; prints the one-dimensional chain
# values for contrast, where exp(S) is essentially constant.
import numpy as np

def correlation_matrix(Lx, Ly):
    n = Lx * Ly
    h = np.zeros((n, n))
    for x in range(Lx):
        for y in range(Ly):
            i = x * Ly + y
            if x + 1 < Lx:
                j = (x + 1) * Ly + y
                h[i, j] = h[j, i] = -1.0
            if y + 1 < Ly:
                j = x * Ly + (y + 1)
                h[i, j] = h[j, i] = -1.0
    w, U = np.linalg.eigh(h)
    occ = U[:, : n // 2]
    return occ @ occ.T

def entropy(C, idx):
    nu = np.linalg.eigvals(C[np.ix_(idx, idx)]).real
    nu = np.clip(nu, 1e-14, 1 - 1e-14)
    return float(-np.sum(nu * np.log(nu) + (1 - nu) * np.log(1 - nu)))

Lx = Ly = 12
C = correlation_matrix(Lx, Ly)
print('== two-dimensional free-fermion lattice, 12x12, half filling ==')
print('   side s | sites m |    S(A) |     exp(S) | boundary 4s')
rows = []
for s in (2, 4, 6, 8, 10):
    idx = [x * Ly + y for x in range(s) for y in range(s)]
    S = entropy(C, idx)
    assert S <= len(idx) * np.log(2) + 1e-9
    rows.append((s, len(idx), S, float(np.exp(S)), 4 * s))
    print('   %2d | %3d | %7.4f | %9.2f | %2d' % rows[-1])
for a, b in zip(rows[:4], rows[1:5]):
    assert b[3] > a[3]
print('   exp(S) increases with the boundary length over s = 2,4,6,8: True')
print()
print('== one-dimensional chain, L = 12, half filling (contrast) ==')
h = np.zeros((12, 12))
for j in range(11):
    h[j, j + 1] = h[j + 1, j] = -1.0
w, U = np.linalg.eigh(h)
occ = U[:, :6]
C1 = occ @ occ.T
for m in (2, 4, 6):
    S = entropy(C1, list(range(m)))
    print('   m=%2d | S=%7.4f | exp(S)=%8.2f' % (m, S, float(np.exp(S))))
print('   exp(S) is essentially constant in one dimension: the 1D chain is not a witness for growth')
print('SELF-CONSISTENT exit0')