# verify_chsh.py — symbolic CHSH computation for the coupling paper.
# Scope: (i) the singlet CHSH value 2 sqrt(2); (ii) the product-state bound 2;
# (iii) invariance of the CHSH value under a local unitary U_A (x) U_B when the
# settings are co-transformed. Everything is computed, not asserted.
import numpy as np
import sympy as sp

def kron(a, b):
    return np.kron(a, b)

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

def rot(axis, theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    if axis == 'x':
        return c * I2 - 1j * s * X
    if axis == 'y':
        return c * I2 - 1j * s * Y
    return c * I2 - 1j * s * Z

def singlet():
    v = np.array([0, 1, -1, 0], dtype=complex) / np.sqrt(2)
    return np.outer(v, v.conj())

def product_state():
    v = np.array([1, 0, 0, 0], dtype=complex)
    return np.outer(v, v.conj())

def correl(rho, A, B):
    op = kron(A, B)
    return float(np.real(np.trace(rho @ op)))

def chsh(rho, a0, a1, b0, b1):
    return correl(rho, a0, b0) + correl(rho, a0, b1) + correl(rho, a1, b0) - correl(rho, a1, b1)

print('== singlet CHSH (numerical) ==')
psi = singlet()
a0, a1 = Z, X
b0 = (Z + X) / np.sqrt(2)
b1 = (Z - X) / np.sqrt(2)   # standard settings; with this ordering the singlet gives S = -2 sqrt(2)
s_singlet = chsh(psi, a0, a1, b0, b1)
print('   S(singlet) = %.12f   (2 sqrt 2 = %.12f)' % (s_singlet, 2 * np.sqrt(2)))
assert abs(abs(s_singlet) - 2 * np.sqrt(2)) < 1e-12   # Tsirelson bound is saturated: |S| = 2 sqrt(2)

print('== product state CHSH (numerical) ==')
s_prod = chsh(product_state(), a0, a1, b0, b1)
print('   S(product) = %.12f   (bound 2)' % s_prod)
assert abs(s_prod) <= 2 + 1e-12

print('== symbolic check of the singlet value ==')
ket = sp.Matrix([0, 1, -1, 0]) / sp.sqrt(2)
rho = ket * ket.conjugate().T
Sx = sp.Matrix([[0, 1], [1, 0]])
Sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Sz = sp.Matrix([[1, 0], [0, -1]])
def E(A, B):
    op = sp.kronecker_product(A, B)
    return sp.simplify(sp.trace(rho * op))
sym_s = sp.simplify(E(Sz, (Sz + Sx) / sp.sqrt(2)) + E(Sz, (Sz - Sx) / sp.sqrt(2))
                   + E(Sx, (Sz + Sx) / sp.sqrt(2)) - E(Sx, (Sz - Sx) / sp.sqrt(2)))
print('   S(singlet) =', sym_s)
assert sp.simplify(sym_s**2 - 8) == 0   # |S| = 2 sqrt(2)

print('== invariance under local unitaries with co-transformed settings ==')
rng = np.random.default_rng(20270101)
for trial in range(5):
    ua = rot('z', rng.uniform(0, 2 * np.pi)) @ rot('y', rng.uniform(0, np.pi))
    ub = rot('y', rng.uniform(0, np.pi)) @ rot('x', rng.uniform(0, np.pi))
    u = kron(ua, ub)
    rho2 = u @ psi @ u.conj().T
    a0p, a1p = ua @ a0 @ ua.conj().T, ua @ a1 @ ua.conj().T
    b0p, b1p = ub @ b0 @ ub.conj().T, ub @ b1 @ ub.conj().T
    s2 = chsh(rho2, a0p, a1p, b0p, b1p)
    print('   trial %d: S = %.12f  (unchanged: %s)' % (trial, s2, abs(s2 - s_singlet) < 1e-12))
    assert abs(s2 - s_singlet) < 1e-12

print('SELF-CONSISTENT exit0')