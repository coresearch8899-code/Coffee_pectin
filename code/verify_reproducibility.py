"""
verify_reproducibility.py - checks the outputs of pectin_complete_analysis_R1.py against the values printed in the
revised manuscript (FBP-D-26-01959, R1). Run after the analysis script; exits with code 1 if any check fails.
Each value is compared after rounding to the number of decimals shown in the manuscript.
"""
import json, re, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
R = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))
T = ROOT / "tables"
S1 = pd.read_csv(T / "TableS1_conditions_summary.csv")
S5 = pd.read_csv(T / "TableS5_purity_breakeven.csv")
S6 = pd.read_csv(T / "TableS6_topsis_yield_electricity.csv").set_index("cond")
P = R["PAS"]

# (label, computed value, value printed in the manuscript, decimals)
CHECKS = [
    ("Drying electricity per batch (kWh), Sect. 3.1", R["E_dry"], 0.8922, 4),
    ("Grinding electricity (kWh), Sect. 3.1", R["E_grind"], 0.0071, 4),
    ("Minimum apparent yield (%)", R["Y_min"], 2.97, 2),
    ("Maximum apparent yield (%)", R["Y_max"], 17.23, 2),
    ("One-way ANOVA F(53,108)", R["F_global"], 1021, 0),
    ("Tukey HSD (pp)", R["HSD"], 0.66, 2),
    ("Mean yield ratio R_Y, 18 pairs", R["RY_mean"], 2.18, 2),
    ("Mean electricity ratio R_E, 18 pairs", R["RE_mean"], 3.81, 2),
    ("Pairs with lower ENY under UAE", R["n_ENY_down"], 17, 0),
    ("ENY ratio of the exception pair", R["ENY_exception_R"], 1.34, 2),
    ("Median MYE, UAE 30->45 min (pp/kWh)", R["MYE_UAE_1"], 20.7, 1),
    ("Median MYE, UAE 45->60 min (pp/kWh)", R["MYE_UAE_2"], -8.4, 1),
    ("Median MYE, CTE 30->45 min (pp/kWh)", R["MYE_CTE_1"], 21.9, 1),
    ("Median MYE, CTE 45->60 min (pp/kWh)", R["MYE_CTE_2"], 13.3, 1),
    ("Mean UAE extraction electricity (kWh)", R["E_UAE"], 0.419, 3),
    ("Mean CTE extraction electricity (kWh)", R["E_CTE"], 0.156, 3),
    ("Median SEC_prod CTE 70 °C (kWh/kg)", R["SEC_prod_median_70"]["CTE"], 44.0, 1),
    ("Median SEC_prod UAE (kWh/kg)", R["SEC_prod_median_70"]["UAE"], 84.9, 1),
    ("Min SEC_prod CTE (kWh/kg)", R["SEC_prod_range"]["CTE"][0], 25.2, 1),
    ("Max SEC_prod UAE (kWh/kg)", R["SEC_prod_range"]["UAE"][1], 148.1, 1),
    ("Pareto front size (Y max, E min)", R["n_pareto"], 12, 0),
    ("Model II R2", R["model2"]["R2"], 0.935, 3),
    ("Model II Q2 (LOCO)", R["model2"]["Q2"], 0.890, 3),
    ("Model II lack-of-fit F", R["lof_F"], 83.8, 1),
    ("UAE optimum time (min)", R["t_opt_UAE"], 49, 0),
    ("DE ANOVA F (acid)", R["DE_F_acid"], 1481, 0),
    ("r(DE, MeO)", R["r_DE_MeO"], 0.959, 3),
    ("Median break-even purity ratio phi*", S5.phi_star.median(), 1.78, 2),
    ("Minimum phi*", S5.phi_star.min(), 0.75, 2),
    ("Maximum phi*", S5.phi_star.max(), 3.13, 2),
    ("Pairs with phi* > 1", int((S5.phi_star > 1).sum()), 17, 0),
    ("Median electricity reduction at equal purity (%)", S5[S5.RENY < 1].ER_eq_pct.median(), 45.2, 1),
    ("TOPSIS CC, UAE citric 10% 30 min", S6.loc["UAE-Cit10-70-30", "CC2"], 0.690, 3),
    ("TOPSIS P(rank 1), UAE citric 10% 30 min", S6.loc["UAE-Cit10-70-30", "P1_2"], 0.395, 3),
    ("Spearman rho R_C=O vs DE_app", R["rho_RCO_DE_UAE"], 0.80, 2),
    ("Spearman rho R_ester vs DE_app", R["rho_Rester_DE_UAE"], -0.20, 2),
    ("PAS inulin (mean)", P["Inulin"]["mean"], 0.45, 2),
    ("PAS 5% citric-acid extract (mean)", P["Citric pectin 5%"]["mean"], -0.50, 2),
    ("Welch p, blend vs inulin", R["PAS_blend_vs_inulin_p"], 0.93, 2),
    ("Smallest Holm-adjusted PAS p", min(v["p_holm"] for v in P.values()), 0.19, 2),
]

ok = True
for label, got, want, d in CHECKS:
    passed = round(float(got), d) == round(float(want), d)
    ok &= passed
    print(f"[{'PASS' if passed else 'FAIL'}] {label:52s} manuscript {want!s:>8}  computed {round(float(got), d)!s:>8}")

# data/*.csv must be identical to the blocks embedded in the script
script = (HERE / "pectin_complete_analysis_R1.py").read_text(encoding="utf-8")
blocks = {"RAW_EXTRACTION": "extraction_runs_yield_electricity.csv", "RAW_OVEN": "pretreatment_drying_cumulative_kWh.csv",
          "RAW_DE": "titration_DE_MeO.csv", "RAW_COUNTS": "prebiotic_log_viable_counts.csv",
          "RAW_FTIR": "atr_ftir_spectra_transmittance.csv"}
for var, name in blocks.items():
    f = ROOT / "data" / name
    if f.exists():
        same = re.search(var + r' = """(.*?)"""', script, re.S).group(1).strip() == f.read_text(encoding="utf-8").strip()
        ok &= same
        print(f"[{'PASS' if same else 'FAIL'}] data/{name} identical to the embedded block")
print(f"\n{len(CHECKS)} manuscript values checked:", "ALL PASS" if ok else "FAILURES FOUND")
sys.exit(0 if ok else 1)
