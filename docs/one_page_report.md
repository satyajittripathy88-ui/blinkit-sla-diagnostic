# Decision Report: Target two weak cells, not every store

## Headline
Only **42.63%** of Whitefield–Lunch and **48.49%** of Andheri–Evening orders met the 10-minute SLA, versus **79.01%** overall and an **80%** target.

## Audience and timeline
Regional operations director; weekly review through the end of next quarter.

## Data source and period
Simulated orders in blinkit_sla.db, 5 Oct–1 Nov 2026; 6,000 orders (5,616 delivered; 384 cancelled). Delivered-only; delivery_minutes <= 10.

## Decision required
Approve targeted reviews for Whitefield–Lunch and Andheri–Evening, not a blanket rider increase.

## What we found
- Overall 79.01%, 0.99 points below target; first 7 days 80.97%, last 7 76.14% (down 4.83 percentage points).
- Whitefield–Lunch: 42.63% (251 delivered), weakest of 24 cells; Andheri–Evening: 48.49% (332) is second.
- Koramangala–Evening: 59.54% (304) is third; all three are below 60% and the 80% target.
- Fruits & Vegetables: 62.40%, versus 81.63% for Household, the next-lowest category (19.23-point gap).
- Daily results are noisy (~200 delivered/day); 31 Oct was lowest at 72.86%, not a stable estimate.

## Evidence
cluster_band_cells.csv; daily_compliance.csv; category_compliance.csv; kpi_summary.csv; focus_delivery_minutes.csv.

## Recommendation
- **Start** a shift-level capacity/dispatch review for Whitefield–Lunch; validate availability, batching and demand first.
- **Review** Andheri–Evening staffing and dispatch; compare weekly cohorts against 48.49%.
- **Investigate** Koramangala–Evening as third priority; validate drivers separately.
- **Check** Fruits & Vegetables handling and order mix; cause unknown.

## Next steps
- Data/analytics lead: validate timestamps and publish weekly cell extract by 9 Dec 2026.
- Whitefield and Andheri managers: submit capacity checks by 11 Dec 2026.
- Rider-fleet lead: propose reversible deployment test by 16 Dec 2026.
- Regional operations director: review by 18 Dec 2026.

## Limitations
All records are simulated. Traffic, distance, rider supply, inventory, batching, weather and promotion exposure are absent; cause unknown. Four weeks is short; daily samples are small. Results are descriptive, not causal. The 80% target applies to every cluster and hour band, not just the overall average.
