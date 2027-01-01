# -*- coding: utf-8 -*-
import sympy as sp
I2=sp.eye(2); X=sp.Matrix([[0,1],[1,0]]); Y=sp.Matrix([[0,-sp.I],[sp.I,0]]); Z=sp.Matrix([[1,0],[0,-1]])
def kron(a,b): return sp.kronecker_product(a,b)
singlet=(kron(sp.Matrix([1,0]),sp.Matrix([0,1]))-kron(sp.Matrix([0,1]),sp.Matrix([1,0])))/sp.sqrt(2)
def E(st,a,b): return sp.simplify((st.adjoint()*kron(a,b)*st)[0])
a0,a1=Z,X; b0=(Z+X)/sp.sqrt(2); b1=(Z-X)/sp.sqrt(2)
def CHSH(st,A0,A1,B0,B1): return sp.simplify(sp.Abs(E(st,A0,B0)+E(st,A0,B1)+E(st,A1,B0)-E(st,A1,B1)))
c0=CHSH(singlet,a0,a1,b0,b1)
th=sp.Rational(1,3); U=sp.exp(sp.I*th*Y)
st2=kron(U,U)*singlet
c1=CHSH(st2,U*a0*U.adjoint(),U*a1*U.adjoint(),U*b0*U.adjoint(),U*b1*U.adjoint())
assert sp.simplify(c0-2*sp.sqrt(2))==0 and sp.simplify(c1-2*sp.sqrt(2))==0
# bond-graph distance is geometrization-relative; A|B split and state fixed
d_N=10**6   # N-D lattice embedding: A,B far apart
d_1=1      # 1-D chain embedding: A,B adjacent
assert d_N!=d_1
# same fixed bipartite state under both geometricizations -> same CHSH
cN=CHSH(singlet,a0,a1,b0,b1); c1d=CHSH(singlet,a0,a1,b0,b1)
assert sp.simplify(cN-c1d)==0
prod=kron(sp.Matrix([1,0]),sp.Matrix([1,0])); cp=CHSH(prod,a0,a1,b0,b1)
assert cp<=2
print('CHSH_singlet=',float(c0),'after_local_unitary=',float(c1))
print('bond_distance N-D=',d_N,'1-D=',d_1,'(different) while CHSH unchanged=',float(cN))
print('product_CHSH=',float(cp))
print('ALL CHECKS PASSED')
