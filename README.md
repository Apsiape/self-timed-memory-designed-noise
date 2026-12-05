# Self-timed memory under designed noise: passive wires fail, a planar front survives

Seth Douglas and Nidhal Mghirbi. Preprint, version 1.0.0, December 2026. [Archive DOI](https://doi.org/10.5281/zenodo.24877728) (all versions); version 1.0.0: [10.5281/zenodo.24877729](https://doi.org/10.5281/zenodo.24877729).

## Abstract

Can a medium keep one classical bit when every timing signal comes from its own local updates? We study finite-state media with independent rate-one proposals, exposed control and data registers, and a reader that receives no time signal. Spatially designed weak omissions erase every device whose data travel through passive, single-use wires behind a two-parent front. The same front supports reliable encoded memory at every depth when the omission rates are independent and identically distributed. This remains true for every fixed-radius stationary factor of independent variables, at a sufficiently small radius-dependent noise strength. The independent-rate threshold supplied by the proof is of order exp(-10^38) or smaller.

Full single-register noise can also forge control words. We construct fixed hardware that survives beyond every prescribed inverse-noise power, using asynchronous two-line voting with northward transfer, and prove that one static field nevertheless erases its entire state before the last legal read on large charts. Isolated lanes with uniformly bounded paired disagreements also admit blank-reset erasure. In three dimensions, a planar voting front instead has error at most min(1,K eta^(1/16)) throughout that interval under every full field of strength at most eta, for 0<eta<=eta_0. Preparation, proposal clocks and readout are ideal, and each error bound concerns a deterministic read time. A planar front is sufficient; whether it is necessary remains open.

## Results

- **Theorem A.** For every fixed 0 < η ≤ 1, one static rule-relative omission field and independent slot resets erase every device in the passive two-parent chart architecture on sufficiently large compatible charts with H comparable to L. At each deterministic read in the theorem's interval, the reader laws have total variation tending to zero, so every allowed binary reader has error at least 1/2 − o(1).
- **Theorem B.** At every compatible depth, the prepared two-parent chart supports reliable encoded classical memory for iid omission-rate laws and common fixed-radius stationary factors of iid innovations. The annealed bound is uniform over the permitted rate laws, charts, inputs and independent slot fields at each deterministic legal read. The threshold depends on the coding radius; the sufficient iid threshold is of order exp(−10^38) or smaller.
- **Theorem 4.1, Section 4.** For every fixed A > 0 there is a fixed finite rule and reader whose error tends uniformly to zero over all full fields, charts and inputs at each deterministic t ≤ min(H/32, η^(−A)). Each fixed member also admits a static field coupling its entire two-input states in O(log L) time at fixed positive noise, with a hardware-dependent constant.
- **Theorem C.** One fixed planar rule and prepared-row encoding retain a classical bit, uniformly over full single-register fields, through min(H/32, exp((log(1/η))^(5/4))), beyond every fixed inverse-noise power. At each fixed positive noise, one static field nevertheless couples its entire two-input states in O((log L)^2) time with probability tending to one, before the last legal read on sufficiently large compatible charts with H = L/8.
- **Section 11.** Sufficient erasure classes include scalar monotone rules, strict blank witnesses and possible births, narrow paired disagreements in isolated lanes, and product-invariant and additive dynamics. The lane criterion requires disjoint registers, no native reads or writes across lanes, and a bound on the entire paired disagreement set, including archives; intermittent tests retain that isolation hypothesis.
- **Theorem D.** On the three-dimensional torus, one fixed rule, prepared-plane encoding and time-blind polynomial reader have error at most min(1, K η^(1/16)) for every 0 < η ≤ η₀, every full single-register field of strength at most η, both inputs, every integral 0 ≤ H ≤ L/8 and each deterministic 0 ≤ t ≤ H/32. Decoding is exact at zero noise.

Toom proved stability for synchronous monotone eroders; Gray's continuous-time stability requires additional hypotheses. Gács constructed asynchronous reliable computation with a self-organizing hierarchy. The two-line voting table is Toom's, as studied by Park. The planar proof uses the deterministic contour theorem of Swart, Szabó and Toninelli and its buffered continuous-time comparison cited in the paper.

## Scope

- Preparation, proposal clocks and readout are ideal.
- Each bound concerns a deterministic read time.
- Classical bits only.
- The literal two-parent fault reading remains open where specified in Section 3.4.
- The necessity of a planar front remains open.

## Archive contents

- `paper/main.pdf` is the manuscript. `paper/` also contains its LaTeX sources, both forms of the abstract, the portable builder and a plain-text description.
- `paper/programs/` contains the finite calculations, exact JSON outputs, the source-consistency utility and their `README.txt`.
- From the archive root, verify all entries in `SHA256SUMS` with `sha256sum -c SHA256SUMS`.

## Build the paper

From `paper/`, with Python 3.9 or later and pdfLaTeX installed, run

```sh
python build.py
```

The script builds in a fresh temporary directory, rejects final warnings and box defects, and copies the PDF to `main.pdf`. Appendix A gives the equivalent isolated invocation:

```sh
python -I -B build.py
```

To build directly, run three passes from `paper/`:

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

## Run the programs

From `paper/programs/`, with Python 3.9 or later:

```sh
python -I -B engine_a.py
python -I -B engine_b.py
python -I -B release_check.py
```

The programs use only the standard library and exact integer or rational arithmetic. The calculation scripts print JSON and write `engine-a.json` and `engine-b.json` beside themselves. They evaluate finite identities and constants; the asymptotic proofs are in the paper. The source-consistency utility reads this repository and prints its result. See [the program description](paper/programs/README.txt).

## Note on AI assistance

The language models Claude Opus 5.5, Claude Fable 5.2, GPT-6.2 Sol and GPT-6.2 Astra assisted with this work; the authors take responsibility for every claim (see "How this work was done" in the paper).

## Citation and license

Douglas, Seth, and Nidhal Mghirbi (2026). *Self-timed memory under designed noise: passive wires fail, a planar front survives*. Version 1.0.0. Zenodo. https://doi.org/10.5281/zenodo.24877729. [Citation metadata](CITATION.cff)

The paper and documentation are licensed under CC BY 4.0. The build script and the contents of `paper/programs/` are available under MIT or Apache-2.0, at your option. [Licensing details](RIGHTS.md)
