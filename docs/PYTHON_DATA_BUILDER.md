# Python data builder

## Purpose

The dashboard runs in the browser and does not need Python while visitors use it. Before the files were separated, the historical data lived in the dashboard JavaScript. This Python script is newly added as a repeatable preparation step: it reads the three aggregated CSV inputs in data/, validates their required fields and basic values, then writes data/dashboard-data.js for the browser to load.

This is not a live connection to an order system, a raw-order ETL pipeline, a Power BI refresh, or a currency-rate service. New operational data appears only after the aggregate CSV inputs are updated and this script is run.

## Inputs

- monthly_metrics.csv: month, order count, eligible delivered count, on-time delivered count, and on-time percentage.
- category_metrics.csv: product category, order count, and merchandise value in BRL.
- state_performance.csv: state code and name, order and unique-customer counts, approximate latitude/longitude, merchandise value and freight value in BRL, and order share.

See DATA_DICTIONARY.md for column definitions and limitations.

## What the script does

1. Reads UTF-8 CSVs using Python's standard-library csv module.
2. Checks that each required column exists and each file contains data.
3. Rejects invalid month formats, duplicate months/categories/states, malformed or non-finite numeric values, and negative or fractional counts.
4. Checks that state coordinates fall within broad Brazil map bounds.
5. Converts each row into the compact object/array shape expected by the dashboard JavaScript.
6. Writes one browser bundle, data/dashboard-data.js, as window.DASHBOARD_DATA.

It does not invent missing values, derive state monthly trends, identify exact addresses, or alter the source CSVs.

## Run it

From the repository root:

    python scripts/build_dashboard_data.py

Only Python 3 and its standard library are required. The script prints the row counts written. Review the CSV and generated JavaScript changes before committing them together.
