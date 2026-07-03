
from pathlib import Path
import json, hashlib
import pandas as pd
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
expected = json.loads((ROOT/'data/locked/tables/locked_manuscript_expected_values.json').read_text(encoding='utf-8'))

# Check figure outputs exist and match locked assets.
manifest = pd.read_csv(ROOT/'data/locked/tables/locked_figure_assets_manifest.csv')
missing=[]; mismatched=[]
for _,r in manifest.iterrows():
    out=ROOT/'outputs/figures'/r.asset_file
    src=ROOT/'data/locked/manuscript_assets'/r.asset_file
    if not out.exists():
        missing.append(str(out)); continue
    h=hashlib.sha256(out.read_bytes()).hexdigest()
    if h != r.sha256:
        mismatched.append(r.asset_file)
assert not missing, f'Missing output figures: {missing}'
assert not mismatched, f'Figure hash mismatch: {mismatched}'

# Check Table 4 numerical anchors.
t4=pd.read_csv(ROOT/'data/locked/tables/Table4_fft_peak_and_target_band_amplitudes.csv')
row=t4[t4['Component'].str.contains('Target-band total', regex=False, na=False)].iloc[0]
assert float(row['No battery amplitude (kW)']) == expected['fft_table4']['target_band_total_no_battery_kw']
assert float(row['Operational baseline amplitude (kW)']) == expected['fft_table4']['target_band_total_operational_baseline_kw']
assert float(row['Spectrum sweet spot amplitude (kW)']) == expected['fft_table4']['target_band_total_spectrum_sweet_spot_kw']
assert float(row['Attenuation, SP vs OP (%)']) == expected['fft_table4']['target_band_total_attenuation_percent_sp_vs_op']

# Check Table 5 rainflow anchors.
t5=pd.read_csv(ROOT/'data/locked/tables/Table5_degradation_diagnostics.csv')
rf=t5[t5['Metric'].eq('Rainflow damage index')].iloc[0]
assert float(rf['Operational baseline']) == expected['main_case']['rainflow_damage_rel_units_yr']['Operational baseline']
assert float(rf['Spectrum sweet spot']) == expected['main_case']['rainflow_damage_rel_units_yr']['Spectrum sweet spot']

print('LOCKED PACKAGE VALIDATION PASSED')
