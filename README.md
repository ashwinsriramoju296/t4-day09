# T4 Day 9 - 3 Simulated Client Deployments (AI-First FDAIPM Forward-Deployment)

Track 4, Day 9 of a 20-day portfolio (GitHub owner: ashwinsriramoju296).
Three sector archetypes, each a working deployment: plan, runnable prototype, tests, before/after, ROI, pricing in local currency, expand plan.

## Deployments

1. `kuwait_desalination/` - Kuwait desalination plant operator (Water / Desalination). Effluent compliance monitor.
2. `bahrain_aluminium/` - Bahrain aluminium smelter (Metals / Critical Minerals). Production and anomaly monitor.
3. `monaco_f1/` - Monaco race event operator (Race Tracks / F1). Race weekend ops monitor.

## Datasets (real, cited)

- `data/desal_effluent.csv` - Carlsbad Desalination Plant effluent chemistry, BCO-DMO dataset 564132, Paytan, A. and Haddad, B. (UC Santa Cruz), CC-BY-4.0. 248 rows.
- `data/alum_smelters.csv` - derived from Zenodo record 7369478, "Open database on global coal and metal mine production", Jasansky, A. et al., Nature Scientific Data (2023), CC-BY-4.0. 656 smelter rows.
- `data/f1_monaco_results.csv` - Formula 1 Monaco GP results 2015-2024 via jolpica-f1 API (CC BY-NC-SA 4.0). 182 rows.

## Run

```bash
pip install -r requirements.txt
python kuwait_desalination/prototype.py
python bahrain_aluminium/prototype.py
python monaco_f1/prototype.py
pytest -q
```

## Live link

No hosted URL is available for a client CRM in this environment. Live link = this repo plus the run logs in `results_log.md` (BLOCKED-TOOL: hosted deployment).
PYEOF