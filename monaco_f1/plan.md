# Deployment 3 - Monaco Race Event Operator (Grand Prix Weekend Operations)

## Client deployment plan

- Sector archetype: Monaco race event operator (grand prix weekend operations).
- Industry (locked): Race Tracks / F1. Country: Monaco.
- Current stack audit: manual race-day reporting, spreadsheet lap/time tracking, no automated reliability or DNF trend analysis, delayed post-event review.
- Pain: high operational cost per weekend; safety and logistics decisions need fast, data-backed insight; DNF and incident rates drive costs.
- Exact AI insertion point: automated DNF-rate-by-season tracking, constructor reliability scoring, grid-to-finish gain analysis, winner frequency.
- What breaks if not deployed: delayed post-event analysis, missed reliability trends, higher incident response cost.

## Embedded prototype

- File: `prototype.py`. Runs on `data/f1_monaco_results.csv` (real data, jolpica-f1, CC BY-NC-SA 4.0).
- Function: load rows, compute DNF rate by season, constructor reliability, grid-to-finish gains, top winners.
- Tests: `tests/test_monaco.py`.

## Before / after workflow

- Before: race results -> spreadsheet -> post-event report -> manual review.
- After: automated ingest -> reliability dashboard -> trend alerts -> faster ops decisions.

## ROI (formula with stated assumptions)

- Assumptions: 1 grand prix weekend, EUR 500,000 operational cost, 5% efficiency gain from data-driven ops = EUR 25,000 saved; plus 1 avoided incident at EUR 100,000.
- Savings = 25,000 + 100,000 = EUR 125,000 per year. Cost = EUR 30,000 per year. Net ROI = (125,000 - 30,000) / 30,000 = 3.17 (317%).

## Pricing (EUR)

- Setup: EUR 15,000. Annual: EUR 30,000. Per-event overage: EUR 2,000.

## Next department to expand into

- Ticketing and crowd-flow analytics (attendance, ingress/egress).

## Deployment metadata

- Entry point: `prototype.py` (load_rows -> dnf_rate_by_season).
- Integration: CSV data loader + statistics (no external API).
- Workflow change: manual post-event reporting -> automated reliability dashboard.
- ROI: see formula above.
- Exit/expand plan: pilot on one race weekend, expand to full season and crowd-flow.
- Thinking skills (>=5): trend analysis, reliability scoring, operational efficiency, incident cost modelling, data storytelling, risk assessment.
- Key insight: DNF rates vary sharply by season, so constructor reliability scoring helps target safety and logistics planning.
- Decision made: use status field (Finished/+N Laps) to define finishers; statuses outside that set count as DNF.
- Risk killed: counting lapped finishers as DNFs; mitigated by including +N Laps as finishes.
- MCPs used: none external (local data only). GitHub (repo creation), Notion (page creation).
- Channel: direct engineering delivery (repo + run logs).
