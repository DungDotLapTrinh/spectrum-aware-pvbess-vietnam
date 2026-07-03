# Spectrum-aware PV-BESS dispatch: public locked reproduction package

This repository accompanies the manuscript **“Spectrum-aware operational optimization of residential photovoltaic-battery systems under time-of-use tariffs: a Vietnam household case with structured sensitivity analyses”** submitted to *Journal of Energy Storage*.

## What this package guarantees

This is a **manuscript-locked public reproduction package**. The notebooks reproduce the final figure assets and locked tables used in the submitted manuscript:

- Figure 1(a)–1(c), Figure 2, and Figure 3: case-study context, workflow, and input context.
- Figures 4–9: main performance, spectrum sweep, representative week, and FFT diagnostics.
- Figure 10 and Appendix Figure A3: battery degradation diagnostics.
- Figures 11–14: robustness and sensitivity diagnostics.
- Appendix Figures A1–A2: monthly bill and grid-exchange diagnostics.

The default notebooks do **not** rerun the full optimization pipeline from raw household monitoring exports. This is intentional: raw household monitoring exports are not public for privacy reasons, and the submitted figure set is locked to avoid numerical drift between the repository and the manuscript.

## Running order

```bash
pip install -r requirements.txt
```

Then run:

1. `notebooks/00_context_workflow_and_input_figures_1_to_3_locked.ipynb`
2. `notebooks/01_main_results_figures_4_to_9_locked.ipynb`
3. `notebooks/02_degradation_figure_10_appendix_A3_locked.ipynb`
4. `notebooks/03_robustness_figures_11_to_14_locked.ipynb`
5. `notebooks/04_appendix_figures_A1_A2_locked.ipynb`

The notebooks write final outputs to `outputs/figures/` and validation summaries to `outputs/tables/`.

## Data availability

Processed 15-min public audit data are provided in `data/processed/`. Raw household monitoring exports are not included in the public repository to protect privacy. The final manuscript figures and locked result tables are provided under `data/locked/`.

## Exactness policy

The package is designed to reproduce the **submitted manuscript figure assets and locked manuscript tables exactly**, rather than to recompute a second version of the manuscript from a slightly different public data pipeline.
