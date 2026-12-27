# Deployment 1 - Kuwait Desalination Plant Operator

## Client deployment plan

- Sector archetype: Kuwait desalination plant operator.
- Industry (locked): Water / Desalination. Country: Kuwait.
- Current stack audit: manual sampling of effluent/brine discharge, lab analysis, spreadsheet logging, periodic compliance reporting. No automated alerting; exceedances found late.
- Pain: late detection of discharge exceedances risks fines, permit loss, environmental harm; high manual lab cost; no trend visibility.
- Exact AI insertion point: automated effluent quality monitoring and exceedance alerting on each sample batch; compliance rate tracking per site and station.
- What breaks if not deployed: continued late exceedance detection, manual reporting burden, risk of regulatory penalty and reputational damage.

## Embedded prototype

- File: `prototype.py`. Runs on `data/desal_effluent.csv` (real data, BCO-DMO 564132, CC-BY-4.0).
- Function: load rows, check each sample against stated thresholds, flag violations, compute per-site compliance rate, emit alerts.
- Tests: `tests/test_kuwait.py`.

## Before / after workflow

- Before: sample -> lab -> spreadsheet -> monthly report -> manual review.
- After: sample -> automated check -> instant alert on exceedance -> dashboard compliance rate -> targeted action.

## ROI (formula with stated assumptions)

- Assumptions: 248 samples/period, 1.5 h manual review per sample at KWD 8/h, 2 exceedance events avoided per year at KWD 15,000 each.
- Savings = (samples * hours * rate) + (events * fine) = (248 * 1.5 * 8) + (2 * 15000) = KWD 2,976 + KWD 30,000 = KWD 32,976 per year.
- Cost = KWD 12,000 per year. Net ROI = (32,976 - 12,000) / 12,000 = 1.75 (175%).

## Pricing (KWD)

- Setup: KWD 8,000. Annual: KWD 12,000. Per-sample overage: KWD 0.5.

## Next department to expand into

- Energy and pump performance monitoring (desalination energy intensity, kWh/m3).

## Deployment metadata

- Entry point: `prototype.py` (load_rows -> analyze).
- Integration: CSV data loader + threshold checker (no external API).
- Workflow change: manual monthly review -> automated per-sample alerting.
- ROI: see formula above.
- Exit/expand plan: pilot on one plant, expand to multi-plant and energy monitoring.
- Thinking skills (>=5): data validation, threshold design, anomaly detection, compliance reporting, stakeholder communication, risk assessment.
- Key insight: most exceedances cluster at Outflow stations, so targeted monitoring there gives the highest leverage.
- Decision made: use stated thresholds as assumptions, not regulatory limits, to keep the prototype honest.
- Risk killed: false confidence from treating 0.0 pH as a real reading; handled as missing.
- MCPs used: none external (local data only). GitHub (repo creation), Notion (page creation).
- Channel: direct engineering delivery (repo + run logs).
