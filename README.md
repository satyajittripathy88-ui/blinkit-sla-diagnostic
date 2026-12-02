# Blinkit Delivery SLA Diagnostic (Simulated Exercise)

Reproducible SQL, spreadsheet-statistics and dashboard-specification project for simulated delivery orders in Mumbai and Bengaluru (5 Oct–1 Nov 2026). Not real Blinkit operational data.

**Finding:** Overall delivered-order compliance is 79.01% against an 80% target. Weakest cells: Whitefield–Lunch 42.63%, Andheri–Evening 48.49%, Koramangala–Evening 59.54%. On time means delivery_minutes <= 10; cancelled orders are excluded.

## Reproduce
Python 3.9+, SQLite 3.25+, openpyxl: python3 generate_data.py && python3 build_exports.py && python3 build_workbook.py. All records are simulated.