# Supply Chain 360 — Interactive Logistics Analytics

A static portfolio dashboard for exploring historical ecommerce orders, delivery reliability, category performance, customer feedback, and delivery destinations.

**[Open the hosted dashboard](https://pri-mej001.github.io/logistics/)** · [Browse this repository](https://github.com/pri-mej001/logistics)

![Supply Chain 360 dashboard preview](dashboard-preview.svg)

## Dashboard features

- KPI cards with metric explanations.
- Monthly order and on-time delivery trends, year filtering, and historical playback.
- Category sales or order counts, with top-five/top-ten controls.
- Payment currency selector for USD, BRL, NGN, EUR, and GBP. Recorded payments, category sales, and destination merchandise and freight amounts use the same selected quote.
- Selectable state destination map and a Reset control. State detail includes orders, customers, merchandise value, freight value, order share, and average merchandise per order.
- Customer-review context, metric notes, and the Power BI screenshot.

## Business questions this dashboard answers

- **How many orders were placed, delivered, and on time?** The KPI cards summarize historical order volume, delivery completion, and the eligible on-time rate.
- **How did order demand and delivery reliability change over time?** The monthly trend compares order volume and on-time performance by month, with year filters and historical playback.
- **Which product categories contribute the most sales or orders?** Category performance ranks the top five or ten categories and switches between sales value and order counts.
- **Which destination states account for the most orders?** The Brazil map and destination ranking show state-level order volume; selecting a state reveals its orders, customers, merchandise value, freight value, share, and average merchandise value per order.
- **What does customer feedback say about service quality?** The review panel shows the average score and low-score share, and reports the observed association between late delivery and lower ratings. It does not claim that delay alone caused the lower ratings.
- **How do monetary totals look in another display currency?** The selector converts historical BRL aggregates to the selected display currency using a current indicative quote. It does not show the historical transaction-time exchange rate.

### Questions that need more data

This version cannot identify which fulfillment stage or carrier causes delays, compare seller-level service, explain cancellations and returns, or forecast future capacity. Those questions need additional operational fields such as seller and carrier identifiers, handoff timestamps, cancellation/return reasons, and current order data.

## Source files

| File | Purpose |
|---|---|
| index.html | Page structure and content; links to external CSS, JavaScript, and dashboard data. |
| assets/css/dashboard.css | Layout, colors, responsive rules, animation, and interaction states. |
| assets/js/dashboard.js | Charts, currency conversion, location selection, category controls, and UI interactions. |
| data/dashboard-data.js | Generated browser data bundle loaded by the dashboard JavaScript. |
| data/monthly_metrics.csv | Aggregated historical monthly order and on-time metrics. |
| data/category_metrics.csv | Aggregated order counts and merchandise values by category. |
| data/state_performance.csv | Aggregated delivery counts and values by Brazilian state, with approximate capital coordinates. |
| scripts/build_dashboard_data.py | Validates the aggregate CSV inputs and regenerates data/dashboard-data.js. |
| docs/PYTHON_DATA_BUILDER.md | Explains what the Python script checks and generates. |
| docs/DATA_DICTIONARY.md | Defines the columns in the three dashboard CSV inputs. |
| dashboard-preview.svg | Static README illustration; the hosted page has the interactive controls. |
| Screenshot 2026-11-17 205007.png | Power BI screenshot preview. |
| powerbi_customer_concentration.csv and powerbi_customer_concentration_kpis.csv | Existing Power BI analysis exports. |
| powerbi_customer_concentration_findings.md | Existing findings summary. |

The dashboard page itself runs in the browser. The Python script is a data-preparation step, not a server and not a live-data connector. It uses only Python's standard library. See [the Python builder notes](docs/PYTHON_DATA_BUILDER.md) and [the data dictionary](docs/DATA_DICTIONARY.md).

## Rebuild the dashboard data bundle

From the repository root, run:

    python scripts/build_dashboard_data.py

The script reads the three CSV files under data/ and writes data/dashboard-data.js. Commit the CSV changes and generated bundle together so the hosted page uses the refreshed aggregates.

## Data and limitations

This version uses an aggregated historical snapshot of Brazilian ecommerce activity. New orders do not flow in automatically; the CSVs must be refreshed and the bundle rebuilt. Currency conversion is separate: the page checks a current indicative Coinbase quote every 60 seconds, but the provider does not guarantee that its quote changes at every check. Converted historical amounts use the current quote, not the exchange rate from each order's date.

Map markers show approximate state-capital locations, not exact addresses, routes, or live courier positions. Available state summaries do not provide state-by-state monthly trends or category breakdowns. Public repository data is aggregated for the dashboard; review all files and access settings before adding business or customer records.

The repository also links to a separate [full project release archive](https://github.com/pri-mej001/logistics/releases/download/v1.0.0/logistics-dropbox-2026-12-03.zip), which may contain the editable Power BI project and other supporting materials not listed in this working dashboard source tree.
