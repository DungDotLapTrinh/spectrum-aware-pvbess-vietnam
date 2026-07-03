# Equation and metric audit

The locked manuscript tables and figures are tied to the following modeling definitions:

- No-battery reference: import, export, and curtailment are computed from native net load and the export cap.
- Operational baseline: continuous linear programming with power balance, battery-state dynamics, SOC limits, power limits, export limits, and non-negativity constraints.
- Annualization: retained full-month quantities are scaled by `8760/(T_ret * Δt)`.
- Net-grid exchange: `g_t = P_imp,t - P_exp,t`.
- Frequency-domain diagnostic: mean-centered FFT, single-sided amplitude, and predefined target periods of 24 h, 12 h, and 8 h.
- Spectral attenuation: proportional reduction of target-band amplitude from the operational baseline to the spectrum sweet spot.
- Rainflow damage: relative damage proxy `D = Σ n_c d_c^α`, with `α = 2.0`.
- High-SOC exposure: annualized hours with SOC above 80% or 90%.

The numerical anchors used for validation are stored in `data/locked/tables/locked_manuscript_expected_values.json`.
