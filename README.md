# discrete_subgroups_with_fermions
Code that helps generate Euler angle, eigenvalue, and circuit data for quantum simulations of discrete SU(2), SU(3) subgroups with fermions.

A Mathematica notebook "euler_angles.nb" can generate SU(2) and SU(3) Euler angles and eigenvalues useful for diagonalizing group elements. Navigate to the part of the notebook where you can SET a group, and several print statements will show up after running all cells.

There are two Python files; the only external library they assume is Qiskit v1.3.0. "binary_polynomials.py" contains hard-coded binary polynomials for SU(3) subgroups. It is a companion file for "squish.py" which reads these binary polynomials and constructs squish circuits (for either Euler angles or eigenvalues) using Qiskit.
