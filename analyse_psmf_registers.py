"""Descriptive analysis of supplied synthetic PSMF registers.
Run from repository root: python analysis/analyse_psmf_registers.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
systems = pd.read_csv(ROOT / "data" / "safety_system_inventory.csv")
sops = pd.read_csv(ROOT / "data" / "sop_register.csv")

system_summary = pd.DataFrame([
    {"Metric": "Systems listed", "Value": len(systems)},
    {"Metric": "Systems marked Validated", "Value": int(systems["ValidationStatus"].str.lower().eq("validated").sum())},
    {"Metric": "Systems with remediation open", "Value": int(systems["ValidationStatus"].str.contains("Remediation open", case=False).sum())},
])
system_summary.to_csv(ROOT / "analysis" / "system_summary.csv", index=False)

sop_summary = pd.DataFrame([
    {"Metric": "SOPs listed", "Value": len(sops)},
    {"Metric": "Mean training completion (%)", "Value": round(sops["TrainingCompletePercent"].mean(), 1)},
    {"Metric": "Minimum training completion (%)", "Value": int(sops["TrainingCompletePercent"].min())},
    {"Metric": "Maximum training completion (%)", "Value": int(sops["TrainingCompletePercent"].max())},
])
sop_summary.to_csv(ROOT / "analysis" / "sop_summary.csv", index=False)

print(system_summary.to_string(index=False))
print(sop_summary.to_string(index=False))
print("\nInterpretation: descriptive register metrics only; they do not establish overall GVP compliance.")
