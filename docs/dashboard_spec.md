# Dashboard Specification — Weekly 10-Minute SLA Diagnostic

All percentages are on a 0–100 scale; all data is simulated.

## W1 Daily Trend
- Source: daily_compliance.csv; Columns: order_date; Rows: compliance_pct.
- Marks: Line, blue, labels off; tooltip date, delivered_orders, compliance_pct. Filter/sort: none; date ascending.
- Annotations: point “Lowest day: 72.86% on 31 Oct (199 delivered orders).” Area over 26 Oct–1 Nov: “Last 7 days: 76.14%, down 4.83 percentage points from first 7 days (80.97%).”
- Values: 5 Oct 76.50%; 1 Nov 73.91%; lowest 31 Oct 72.86%.

## W2 Cluster-Band Cells
- Source: cluster_band_cells.csv; Columns: compliance_pct; Rows: cell_label.
- Marks: Bar; three bottlenecks accent, others grey; labels 2 decimals. Filter/sort: city filter on dashboard; compliance ascending; 24 cells.
- Annotation: “Three weakest cells are below 60%; target is 80%.”
- Values: Whitefield–Lunch 42.63%; Andheri–Evening 48.49%; Koramangala–Evening 59.54%.

## W3 Worst N
- Source: same CSV; Columns: compliance_pct; Rows: cell_label; Marks: Bar, muted red, labels 2 decimals.
- Parameter: p_N, Integer, current 3, allowed 3–7, step 1. Filter/sort: Bottom p_N by compliance, ascending; excluded from city filter.
- Annotation: “Lowest N cells nationally; city filter intentionally excluded.”
- Values: N=3 shows the three W2 bottlenecks; N=5 adds Powai–Evening 74.26% and Powai–Lunch 77.87%.
- Action: W2 Filter Action on Select targets W3, cell_label to cell_label; clear = Show all values. Selecting Whitefield–Lunch makes W3 show only that cell (42.63%).

## W4 Category
- Source: category_compliance.csv; Columns: compliance_pct; Rows: category; Marks: Bar, Fruits & Vegetables accent, others grey, labels 2 decimals.
- Filter/sort: none; ascending. Annotation: “Fruits & Vegetables is 19.23 points below the 81.63% next-lowest category.”
- Values: Fruits & Vegetables 62.40%; Household 81.63%; Snacks & Beverages 83.56%; Personal Care 84.57%; Dairy & Bread 84.74%.

## W5 Big Numbers
- Source: kpi_summary.csv; no Rows/Columns; three enlarged Text worksheets, no filters. Values: overall 79.01%; first 7 days 80.97%; last 7 days 76.14%.

## Dashboard assembly
Fixed 1200 × 768; title “10-Minute Delivery Promise | Weekly Cluster Diagnostic | 5 Oct–1 Nov 2026”. Layout: W5 top; W1 middle-left; W2 middle-right; W3 below W2; W4 bottom. City dropdown applies to W2 only. W1/W4/W5 lack city; W3 excluded to preserve national Bottom-N. W2 click-to-filter W3 uses Filter Action on Select, mapped cell_label; clearing selection shows all.

## Five-point story
1. “79.01% overall compliance is 0.99 points below the 80% target.” W5; annotate baseline.
2. “Last-seven-day compliance fell 4.83 points to 76.14%.” W1; annotate first seven days 80.97%.
3. “The weakest cell is Whitefield–Lunch at 42.63%.” W2; annotate 251 delivered.
4. “Three cells are below 60% compliance.” W3 at N=3; annotate 42.63%, 48.49%, 59.54%.
5. “Fruits & Vegetables compliance is 62.40%, 19.23 points below next-lowest.” W4; annotate “cause unknown”.

If Tableau Public lacks native Bottom-N parameter/story support, use a sorted first-N view and retain story captions as text; state the edition limitation.
