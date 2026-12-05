Finite identities and constants for Self-timed memory under designed noise: passive wires fail, a planar front survives

From this directory, with Python 3.9 or later:
python -I -B engine_a.py
python -I -B engine_b.py
python -I -B release_check.py

engine_a.py uses integer arithmetic and fractions.Fraction. engine_b.py uses
integer arithmetic and a separate rational-number representation. They compute
the displayed planar-front constants, contour and growth inequalities,
fixed-stencil design margins, finite Boolean implications, and the two-lane OR
counterexample's exact inequalities. Each prints JSON and writes its respective
engine-a.json or engine-b.json beside the script. The 84 shared fields agree.
The shipped JSON files are the exact outputs.

These are finite identities and constants, not the asymptotic proofs. The
size-uniform memory, erasure and small-noise limits are analytical arguments
in the paper. No floating-point fit or simulation supplies a theorem.

release_check.py checks the local manuscript's structural inventory, references,
abstract, statement qualifications, exact calculation data and repository
manifest. It reads only this repository and prints its result. It needs no
other source folder and does not change any file. The scripts use only the
Python standard library. Appendix A's calculation and utility commands run
here; its build command runs from the parent paper directory.
