# AI-Assisted Drafting and Validation Log

## Exact prompt
**Task:** Draft a one-page operational decision report using only verified numbers.
**Context:** Simulated four-week Blinkit 10-minute SLA diagnostic; decide whether to target rider/staff capacity and reviews at cluster-hour cells rather than add riders everywhere.
**Constraints:** Do not calculate or alter numbers. Do not invent causes; say “cause unknown”. Distinguish percentage points from percentages. State daily results are noisy at about 200 delivered orders/day. Under 350 words; include decision, findings, evidence paths, verb-led recommendations, owners/due dates and limitations.
**Verified numbers:** Overall 79.01%; target 80%; first 7 days 80.97%; last 7 days 76.14%; Whitefield–Lunch 42.63% (251 delivered); Andheri–Evening 48.49% (332); Koramangala–Evening 59.54% (304); Fruits & Vegetables 62.40%; Household 81.63%; lowest daily 72.86% on 31 Oct (199 delivered); 6,000 total, 5,616 delivered, 384 cancelled; boundary delivery_minutes <= 10.
**Format:** Markdown sections: Headline, Audience and timeline, Data source and period, Decision required, What we found, Evidence, Recommendation, Next steps, Limitations.

## First-draft review and prompt changes
1. Initial wording implied rider shortages caused weak cells; no rider-supply or traffic fields exist. Fix: prohibit invented causes and frame drivers as hypotheses. Final report says cause unknown.
2. Initial wording called a 4.83-point difference a “4.83% decline”. Fix: require percentage-point wording and preserve supplied values.
3. Initial recommendation proposed blanket rider additions. Fix: require each action to name a cell/category and make capacity changes conditional on validation.

## Validation note
- Title: Blinkit Delivery SLA Diagnostic — AI-assisted report drafting.
- Sources: five Part B CSV exports and blinkit_sla.db.
- AI usage: prose drafting only from supplied verified figures; no recomputation requested.
- Manual checks: re-ran table/status counts and SLA queries; checked export row counts and key values; compared workbook formulas and report figures with Part B.
- Changes made: removed causal claims, corrected percentage-point wording, replaced blanket staffing with targeted validation.
- Analysis limits: simulated data only; no traffic, distance, rider availability, inventory, batching or weather; descriptive, not causal.
