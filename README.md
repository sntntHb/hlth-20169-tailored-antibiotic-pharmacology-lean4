# HLTH-20169: Pure Lean 4 Formal Resolution of HLTH-20169: Tailored Antibiotic Pharmacology, PK/PD AUC/MIC Target Attainment, and TDM Stewardship

[![Verify Lean 4](https://github.com/sntntHb/hlth-20169-tailored-antibiotic-pharmacology-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20169-tailored-antibiotic-pharmacology-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25489272.svg)](https://doi.org/10.5281/zenodo.25489272)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20169** (Federico Pea, *"Grand challenge in antibiotic pharmacology: A major step toward tailored antimicrobial treatment in very complex clinical scenarios of infectious risk management"*, *Frontiers in Antibiotics*, 2022, `doi:10.3389/frabi.2022.1016760`).

## Verification
```bash
lean -o TailoredAntibioticPharmacologyResolution.olean TailoredAntibioticPharmacologyResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25489272`](https://doi.org/10.5281/zenodo.25489272)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25489271`](https://doi.org/10.5281/zenodo.25489271)
