# Workora Pharmacovigilance — Task 7: Final PSMF Summary

**Deliverable:** PSMF Main Body Summary PDF  
**Evidence:** Supplied synthetic SOP register and safety-system inventory  
**Purpose:** Educational training exercise only

## Project overview
This repository contains a structured Pharmacovigilance System Master File (PSMF) summary based on the supplied checklist and registers. It covers QPPV responsibilities, organisational structure, sources of safety data, computerised systems, PV processes, performance indicators, quality system and annexes.

## Key register observations
- **Computerised systems:** 4 listed; 1 marked Validated; 3 marked Remediation open.
- **SOP register:** 8 SOPs listed.
- **SOP training completion:** mean 94.0%; range 87%–98%.
- The registers do not establish that all staff are trained, all processes are effective, or the system is fully compliant. Open remediation items require documented ownership, action plans, due dates and closure evidence.

## Important limitations
The source pack states that all cases and identifiers are fictional and de-identified, and that the material is for educational analysis only—not clinical care or regulatory submission. The source files do not provide a named legal entity, company address, QPPV identity/contact details, deputy QPPV, full organisational chart, countries/products covered, contractual arrangements, vendor list, safety database hosting/location, detailed data flows, validation evidence, audit history, CAPA records, or actual performance targets. These fields are explicitly marked as not provided / requiring confirmation rather than invented.

## Repository structure
```text
.
├── README.md
├── .gitignore
├── data/
│   ├── safety_system_inventory.csv
│   └── sop_register.csv
├── analysis/
│   ├── analyse_psmf_registers.py
│   ├── system_summary.csv
│   └── sop_summary.csv
├── docs/
│   └── PSMF_Main_Body_Summary.pdf
└── references/
    ├── evidence_pack_readme.txt
    └── psmf_section_checklist.txt
```

## Run the analysis
```bash
pip install pandas
python analysis/analyse_psmf_registers.py
```

## GitHub upload
1. Create a repository named `workora-psmf-task-7`.
2. Extract the ZIP and upload all files and folders.
3. Commit with message: `Add PSMF summary and supporting registers`.
4. Use `docs/PSMF_Main_Body_Summary.pdf` as the primary submission proof.

## Disclaimer
Synthetic educational exercise only. Not an actual PSMF, regulatory filing, or evidence of compliance. Verify all details and applicable current regulatory requirements before any real-world use.
