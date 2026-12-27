# Deployment 2 - Bahrain Aluminium Smelter

## Client deployment plan

- Sector archetype: Bahrain aluminium smelter.
- Industry (locked): Metals / Critical Minerals. Country: Bahrain.
- Current stack audit: manual production reporting from potlines, spreadsheet energy tracking, no automated anomaly detection, delayed root-cause analysis.
- Pain: energy is the dominant cost; undetected drift in output/recovery wastes energy and metal; manual reporting delays decisions.
- Exact AI insertion point: automated per-facility production tracking, year-over-year change, and anomaly flagging (z-score) on output tonnes.
- What breaks if not deployed: continued energy waste, late detection of potline degradation, missed production targets.

## Embedded prototype

- File: `prototype.py`. Runs on `data/alum_smelters.csv` (real data, Zenodo 7369478, CC-BY-4.0).
- Function: load rows, group by facility, compute annual totals, facility summaries, anomaly flags, top producers.
- Tests: `tests/test_bahrain.py`.

## Before / after workflow

- Before: potline data -> spreadsheet -> monthly report -> manual review.
- After: automated ingest -> per-facility dashboard -> anomaly alert -> targeted maintenance.

## ROI (formula with stated assumptions)

- Assumptions: 65 facilities monitored, 2% energy saving on 50,000 t/yr at BHD 1,200/t energy cost, detection 3 weeks earlier.
- Savings = 50,000 * 0.02 * 1200 = BHD 1,200,000 per year. Cost = BHD 60,000 per year. Net ROI = (1,200,000 - 60,000) / 60,000 = 19.0 (1900%).

## Pricing (BHD)

- Setup: BHD 25,000. Annual: BHD 60,000. Per-facility overage: BHD 500.

## Next department to expand into

- Carbon/anode consumption and emissions tracking (scope 1/2).

## Deployment metadata

- Entry point: `prototype.py` (load_rows -> facility_summary -> anomaly_flags).
- Integration: CSV data loader + statistics (no external API).
- Workflow change: manual monthly reporting -> automated per-facility anomaly alerting.
- ROI: see formula above.
- Exit/expand plan: pilot on one smelter line, expand to all lines and carbon tracking.
- Thinking skills (>=5): data cleaning, statistical anomaly detection, benchmarking, cost modelling, maintenance prioritisation, risk assessment.
- Key insight: a small number of facilities drive most output variance, so targeting them first maximises ROI.
- Decision made: use z-score on latest output per facility as the anomaly signal; simple and explainable.
- Risk killed: overfitting to one facility; mitigated by global statistics across 65 facilities.
- MCPs used: none external (local data only). GitHub (repo creation), Notion (page creation).
- Channel: direct engineering delivery (repo + run logs).
