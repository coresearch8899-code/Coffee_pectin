# Coffee pulp pectin: electricity–yield trade-offs of ultrasound-assisted and conventional extraction

Analysis code and data for the manuscript *Electricity–yield trade-offs in ultrasound-assisted and conventional
pectin extraction from coffee pulp: A metered bench-scale assessment* (Food and Bioproducts Processing,
manuscript FBP-D-26-01959, revision 1).

## Contents

| Path | Content |
|---|---|
| `code/pectin_complete_analysis_R1.py` | Complete analysis. All data are embedded in STEP 1, so the script needs no input file. It writes every statistic, table and figure reported in the manuscript and supplementary material. |
| `code/verify_reproducibility.py` | Re-reads `results.json` and checks 40 values against the numbers printed in the manuscript. |
| `data/*.csv` | Plain-text copies of the embedded data (for use outside Python). The verification script checks that they are identical to the embedded blocks. |
| `requirements.txt` | Package versions used for the published results. |

### Data files

| File | Description |
|---|---|
| `extraction_runs_yield_electricity.csv` | 54 conditions × 3 independent runs: mode (CTE/UAE), acid, concentration (% w/v), temperature (°C), time (min), apparent yield Y1–Y3 (% dry basis) and metered extraction electricity E1–E3 (kWh) |
| `pretreatment_drying_cumulative_kWh.csv` | Cumulative oven electricity at 3, 22 and 25 h, three 1000 g batches of fresh coffee pulp |
| `pretreatment_grinding_kWh.csv` | Grinding electricity, three 100 g batches |
| `titration_DE_MeO.csv` | Apparent degree of esterification and methoxyl content (%) of the 45 min extracts, three runs each (values calculated from the titrations; titration volumes are not included) |
| `prebiotic_log_viable_counts.csv` | log10 CFU mL⁻¹ at 0 and 24 h, three replicates; P = *L. rhamnosus* TISTR 047 (glucose-free MRS), E = *E. coli* ATCC 8739 (M9); substrates at 1% (w/v) and controls |
| `atr_ftir_spectra_transmittance.csv` | ATR–FTIR spectra (%T) of four extracts and two commercial pectins, 399–4000 cm⁻¹ |

## Reproduce

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cd code
python pectin_complete_analysis_R1.py      # ~6 min; writes ../figures, ../tables, ../results.json, ../calculation_log.txt
python verify_reproducibility.py          # PASS/FAIL against the manuscript values
```

Random seeds are fixed (2026, 2027, 2028), so the bootstrap and Monte-Carlo results are reproduced exactly.
`calculation_log.txt` lists every step in the order of the manuscript, with formulas and worked examples.

STEPs 12–13 reproduce the Pectin Sustainability Index and three-criterion ranking of the original submission.
These analyses were withdrawn in revision 1 and are kept only for traceability. The revised analyses are in STEP 13R.

## Output map

| Manuscript item | Output |
|---|---|
| Fig. 1–7 | `figures/Fig1_*` … `Fig7_*` (.tif, .pdf, .png) |
| Table 2, 3, 4 | `tables/T2_factorial_anova.csv`, `T3_matched_pairs_70C.csv`, `T4_modelII_coefficients.csv` |
| Table 5 | `tables/T5_quality_psi_topsis.csv` (Y, DE, MeO, E, ENY, SEC columns) and `TableS3_DE_residual_acid.csv` |
| Tables 6, 7 | `tables/T6_ftir_bands.csv`, `T7_ftir_quant.csv` |
| Tables S1–S8 | `tables/TableS1_conditions_summary.csv`, `TableS2_DE_anova.csv`, `TableS3_DE_residual_acid.csv`, `T7_ftir_quant.csv` (S4), `TableS5_purity_breakeven.csv`, `TableS6_topsis_yield_electricity.csv`, `TableS7_PAS.csv`, `TableS8_viable_counts.csv` |
