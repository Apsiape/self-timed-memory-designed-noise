Self-timed memory under designed noise: passive wires fail, a planar front survives
Version 1.0.0, December 2026

Can a medium keep one classical bit when every timing signal comes from its own local updates? We study finite-state media with independent rate-one proposals, exposed control and data registers, and a reader that receives no time signal. Spatially designed weak omissions erase every device whose data travel through passive, single-use wires behind a two-parent front. The same front supports reliable encoded memory at every depth when the omission rates are independent and identically distributed. This remains true for every fixed-radius stationary factor of independent variables, at a sufficiently small radius-dependent noise strength. The independent-rate threshold supplied by the proof is of order exp(-10^38) or smaller.

Full single-register noise can also forge control words. We construct fixed hardware that survives beyond every prescribed inverse-noise power, using asynchronous two-line voting with northward transfer, and prove that one static field nevertheless erases its entire state before the last legal read on large charts. Isolated lanes with uniformly bounded paired disagreements also admit blank-reset erasure. In three dimensions, a planar voting front instead has error at most min(1,K eta^(1/16)) throughout that interval under every full field of strength at most eta, for 0<eta<=eta_0. Preparation, proposal clocks and readout are ideal, and each error bound concerns a deterministic read time. A planar front is sufficient; whether it is necessary remains open.

The manuscript is main.pdf; main.tex and its section files are the LaTeX sources. The bibliography is in references.tex and the figure is native TikZ. The finite calculations, exact JSON outputs and source-consistency utility are in programs/.

Build from this directory with Python 3.9 or later and pdfLaTeX installed:
python build.py
The script builds in a fresh temporary directory and copies the clean PDF to main.pdf.
