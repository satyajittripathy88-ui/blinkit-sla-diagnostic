# Requirements & KPI Definition

## Stakeholder grid
| Stakeholder | Interest | Influence | Quadrant | Action | Official number |
|---|---|---|---|---|---|
| Regional operations director | Cares a lot | Can approve/block | Manage Closely | Weekly decision review; approve interventions | KPI owner |
| Dark-store managers | Cares a lot | Can change work | Manage Closely | Validate constraints; own cluster plans | Store operations |
| Rider-fleet lead | Cares a lot | Can change work | Manage Closely | Co-design reversible capacity tests | Rider allocation |
| Data/analytics team | Cares a lot | Can change work | Manage Closely | Maintain SQL and weekly QA | Official delivery-time/compliance calculation |
| Finance | Cares less | Can approve/block | Keep Satisfied | Provide cost guardrails | Staffing/rider costs |
| Category team | Cares a lot | Cannot change work | Keep Informed | Share category/promotion context | Category definitions |
| Customer support | Cares a lot | Cannot change work | Keep Informed | Share complaint themes | Complaint counts |
| City leadership | Cares less | Cannot change work | Monitor | Escalate only if needed | None |

Quadrants: high/high Manage Closely; high/low Keep Informed; low/high Keep Satisfied; low/low Monitor. Analytics owns the official delivery-time calculation; the director owns the KPI.

## Questions and playback
| Poor question | Open-ended replacement | Why poor |
|---|---|---|
| “Bar or line chart?” | “What decisions must the weekly view support, and what comparisons help?” | Design before decision context. |
| “Should it be real-time?” | “How quickly must a failing cluster be identified, and how often can the team act?” | Assumes faster is better despite weekly cadence. |
| “List every late order?” | “Which breakdowns reveal where late delivery concentrates and what action to take?” | Transaction list, not pattern. |

**Playback:** The opening request was a real-time list of every late order. The actual decision is whether to add riders/staff to a specific cluster and hour band or hold back promotions there. A weekly city average is too broad and daily reporting is not actionable. Build a weekly diagnostic by city, cluster, hour band and category, rank weak cells and support action with delivery-time distributions. Success is at least 80% of delivered orders within 10 minutes in every cluster and hour band.

## Ask → Need → Build
| Ask | Need | Build |
|---|---|---|
| Real-time dashboard | Identify failing cluster-hour in weekly review | Weekly cluster × band dashboard |
| Every late order | Find repeated concentrations | Ranked cells and focus distributions |
| City average | Compare segments with 80% target | City, cluster, band and category views |

**Need statement:** The regional operations director needs to prioritise cluster-hour interventions in the weekly review so that at least 80% of delivered orders meet the 10-minute promise in every cluster and hour band by the end of the next quarter.

## KPI definition
| Field | Definition |
|---|---|
| Name | Sub-10-Minute Compliance |
| Definition | Delivered orders taking 10 minutes or less; cancelled orders excluded. |
| Question | What share of delivered orders met the promise in this period/segment? |
| Formula | SUM(within_sla) × 100 / COUNT(delivery_minutes); within_sla=1 iff delivery_minutes <= 10; delivered-only denominator. |
| Counted on | Delivered orders with non-NULL delivery_minutes |
| Date used | order_date |
| Cut by | City, cluster, hour band, category; weekly |
| Target | At least 80% in every cluster and hour band |
| Deadline | End of next quarter |
| Starting point | **79.01%** |
| Owner | Regional operations director |
| Source | orders in blinkit_sla.db; dark_stores and hour_bands |

**Boundary note:** Exactly 10 minutes is on time. Inclusive <=10 gives **79.01%**; strict <10 gives **57.75%**, a 21.26-point difference. Keep the boundary consistent across SQL, workbook and dashboard.

## Decision log and scope
| Date | Decision | Roles aligned (exercise assumption) | Why |
|---|---|---|---|
| 2026-12-02 | Inclusive <=10; delivered only | Director, analytics lead | Locks numerator and denominator |
| 2026-12-02 | Weekly cluster-hour diagnostic, not real-time | Director, managers, fleet lead | Matches action cadence |
| 2026-12-02 | Seed 1010 and fixed exports | Analyst, analytics lead | Reproducibility |

**Out of scope:** real-time alerts (weekly action cadence); customer-level case management (segment patterns are the goal); causal attribution (no traffic, distance, rider supply, weather, inventory or batching fields); production integration (simulated data only).
