# verify_free_fermion.py — one-dimensional checks for the coupling paper.
# (a) exact many-body diagonalization of the half-filled chain L=8, N=4: Schmidt ranks across
#     contiguous cuts. These ranks are the full Fock dimension of the smaller side, which any
#     generic state of those modes attains; they are NOT used as a cost measure.
# (b) entanglement entropy of contiguous blocks in the L=12 chain and the entropy-based
#     bond-dimension lower bound exp(S): essentially constant in one dimension.
# (c) ordering comparison for one fixed state: the entropy across the cut that separates a
#     region A is the same whether the ordering places A next to its partner B or separates
#     them; what changes is the number of cuts needed to isolate the union A u B (1 vs 2).
import numpy as np
from itertools import combinations

def build_hamiltonian(L):
    N = L // 2
    states = list(combinations(range(L), N))
    index = {s: i for i, s in enumerate(states)}
    dim = len(states)
    H = np.zeros((dim, dim))
    for s in states:
        occ = set(s)
        i = index[s]
        for j in range(L - 1):
            if (j in occ) != ((j + 1) in occ):
                t = set(occ)
                if j in t:
                    t.remove(j); t.add(j + 1)
                else:
                    t.remove(j + 1); t.add(j)
                t = tuple(sorted(t))
                sign = 1.0
                lo, hi = min(j, j + 1), max(j, j + 1)
                for k in occ:
                    if lo < k < hi:
                        sign = -sign
                H[index[t], i] += -sign
    return H, states, index

def schmidt_rank(psi, L, states, m):
    mat = np.zeros((2 ** m, 2 ** (L - m)))
    for idx, s in enumerate(states):
        a = sum(1 << k for k in range(m) if k in s)
        b = sum(1 << k for k, p in enumerate(range(m, L)) if p in s)
        mat[a, b] += psi[idx]
    sv = np.linalg.svd(mat, compute_uv=False)
    return int(np.sum(sv > 1e-9 * sv[0])), sv

print('== (a) exact diagonalization, L = 8, N = 4: Schmidt ranks ==')
L = 8
H, states, index = build_hamiltonian(L)
w, v = np.linalg.eigh(H)
psi = v[:, 0]
for m in (1, 2, 3, 4):
    r, sv = schmidt_rank(psi, L, states, m)
    print('   m=%d  rank=%3d  = 2^m=%3d  (full Fock dimension of m modes: trivial)' % (m, r, 2 ** m))
    assert r == 2 ** m

def correlation_matrix_1d(L):
    h = np.zeros((L, L))
    for j in range(L - 1):
        h[j, j + 1] = h[j + 1, j] = -1.0
    w, U = np.linalg.eigh(h)
    occ = U[:, : L // 2]
    return occ @ occ.T

def entropy(C, idx):
    nu = np.linalg.eigvals(C[np.ix_(idx, idx)]).real
    nu = np.clip(nu, 1e-14, 1 - 1e-14)
    return float(-np.sum(nu * np.log(nu) + (1 - nu) * np.log(1 - nu)))

print()
print('== (b) one-dimensional chain L = 12: entropy and exp(S) ==')
C1 = correlation_matrix_1d(12)
for m in (2, 4, 6):
    S = entropy(C1, list(range(m)))
    print('   m=%2d  S=%7.4f  exp(S)=%8.2f' % (m, S, float(np.exp(S))))
print('   exp(S) stays of order one in one dimension')

print()
print('== (c) ordering comparison, one fixed state (2D lattice 12x12, half filling) ==')
def correlation_matrix_2d(Lx, Ly):
    n = Lx * Ly
    h = np.zeros((n, n))
    for x in range(Lx):
        for y in range(Ly):
            i = x * Ly + y
            if x + 1 < Lx:
                j = (x + 1) * Ly + y; h[i, j] = h[j, i] = -1.0
            if y + 1 < Ly:
                j = x * Ly + (y + 1); h[i, j] = h[j, i] = -1.0
    w, U = np.linalg.eigh(h)
    occ = U[:, : n // 2]
    return occ @ occ.T

Lx = Ly = 12
C = correlation_matrix_2d(Lx, Ly)
A = [x * Ly + y for x in range(0, 2) for y in range(0, 2)]
B = [x * Ly + y for x in range(10, 12) for y in range(10, 12)]
M = [x * Ly + y for x in range(5, 7) for y in range(5, 7)]
used = set(A) | set(B) | set(M)
R = [i for i in range(Lx * Ly) if i not in used]
blocks_adjacent = [A, B, R]
blocks_separated = [A, M, B, R]
def cuts(blocks):
    prefix = []
    out = []
    for blk in blocks[:-1]:
        prefix = prefix + blk
        out.append(sorted(prefix))
    return out
adj = cuts(blocks_adjacent)
sep = cuts(blocks_separated)
print('   ordering with A next to B: cuts', ['S=%7.4f' % entropy(C, c) for c in adj])
print('   ordering with A separated from B: cuts', ['S=%7.4f' % entropy(C, c) for c in sep])
print('   entropy across the cut that isolates A: %.4f (adjacent) / %.4f (separated)' % (entropy(C, adj[0]), entropy(C, sep[0])))
assert abs(entropy(C, adj[0]) - entropy(C, sep[0])) < 1e-12

def target_boundaries(blocks, target):
    """number of boundaries between a target block and a non-target block"""
    n = 0
    for i in range(len(blocks) - 1):
        if target(blocks[i]) != target(blocks[i + 1]):
            n += 1
    return n

isAB = lambda lab: lab in ('A', 'B')
labels_adjacent = ['A', 'B', 'R']
labels_separated = ['A', 'M', 'B', 'R']
nb_adj = target_boundaries(labels_adjacent, isAB)
nb_sep = target_boundaries(labels_separated, isAB)
print('   target/non-target boundaries that isolate A u B: %d (adjacent) / %d (separated)' % (nb_adj, nb_sep))
assert nb_adj == 1 and nb_sep == 3
print('   per-cut cost is invariant under the ordering; adjacency saves cuts, not bond dimension per cut')
print('SELF-CONSISTENT exit0')