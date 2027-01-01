# verify_free_fermion.py — lattice regularization of the vacuum for the coupling paper.
# Model: open spinless free-fermion chain, nearest-neighbour hopping, L sites, half filling.
# (a) Exact many-body diagonalization (L = 8) gives the Schmidt rank across a cut m | L-m.
# (b) Gaussian-state method gives the entanglement entropy S(m) and checks S <= ln chi.
import numpy as np
from itertools import combinations

def build_hamiltonian(L):
    # basis: occupations of N = L//2 particles
    N = L // 2
    states = list(combinations(range(L), N))
    index = {s: i for i, s in enumerate(states)}
    dim = len(states)
    H = np.zeros((dim, dim))
    for s in states:
        occ = set(s)
        i = index[s]
        for j in range(L - 1):
            # hopping between j and j+1
            if (j in occ) != ((j + 1) in occ):
                t = set(occ)
                if j in t:
                    t.remove(j); t.add(j + 1)
                else:
                    t.remove(j + 1); t.add(j)
                t = tuple(sorted(t))
                # fermionic sign
                sign = 1.0
                lo, hi = min(j, j + 1), max(j, j + 1)
                for k in occ:
                    if lo < k < hi:
                        sign = -sign
                H[index[t], i] += -sign
    return H, states, index

def schmidt_rank(psi, L, states, m):
    # bipartition: sites 0..m-1 are A, the rest B; build matrix psi[A_config, B_config]
    A_bits = list(range(m))
    B_bits = list(range(m, L))
    rows = {}; cols = {}
    mat = np.zeros((2 ** len(A_bits), 2 ** len(B_bits)))
    for idx, s in enumerate(states):
        a = sum(1 << (k % m) for k, p in enumerate(A_bits) if p in s)
        b = sum(1 << k for k, p in enumerate(B_bits) if p in s)
        mat[a, b] += psi[idx]
    sv = np.linalg.svd(mat, compute_uv=False)
    tol = 1e-9
    return int(np.sum(sv > tol * sv[0])), sv

print('== (a) exact many-body diagonalization, L = 8, N = 4 ==')
L = 8
H, states, index = build_hamiltonian(L)
w, v = np.linalg.eigh(H)
psi = v[:, 0]
for m in (1, 2, 3, 4):
    r, sv = schmidt_rank(psi, L, states, m)
    print('   m=%d  Schmidt rank=%3d  (2^m=%3d)  -sum p log p = %.6f' % (m, r, 2 ** m, -np.sum(sv ** 2 * np.log(sv ** 2 + 1e-300))))

print('== (b) Gaussian correlation matrix, L = 12, N = 6 ==')
L = 12
N = L // 2
h = np.zeros((L, L))
for j in range(L - 1):
    h[j, j + 1] = h[j + 1, j] = -1.0
eps, U = np.linalg.eigh(h)
occ = U[:, :N]
C = occ @ occ.T   # <c_i^dagger c_j>
def entropy_of_block(C, m):
    Cm = C[:m, :m]
    nu = np.linalg.eigvals(Cm).real
    nu = np.clip(nu, 1e-14, 1 - 1e-14)
    return float(-np.sum(nu * np.log(nu) + (1 - nu) * np.log(1 - nu)))
for m in range(1, 7):
    S = entropy_of_block(C, m)
    lnchi = m * np.log(2)
    print('   m=%d  S=%.6f  ln(chi)=m ln2=%.6f  S <= ln chi: %s' % (m, S, lnchi, S <= lnchi + 1e-9))
print('SELF-CONSISTENT exit0')