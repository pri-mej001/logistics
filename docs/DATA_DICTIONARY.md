# Dashboard data dictionary

These files contain historical aggregate metrics used to build the interactive page. Monetary source values are Brazilian reais (BRL). They contain state-level summaries rather than order-level delivery addresses.

## monthly_metrics.csv

| Column | Meaning |
|---|---|
| month | Calendar month in YYYY-MM format. |
| orders | Count of orders in that month. |
| eligible_delivered | Delivered orders eligible for the on-time calculation; blank where the source has no observation. |
| on_time_delivered | Eligible delivered orders arriving by the estimated date; blank where unavailable. |
| on_time_rate_pct | On-time delivered divided by eligible delivered, as a percentage; blank where unavailable. |

## category_metrics.csv

| Column | Meaning |
|---|---|
| category | Product category name. |
| orders | Historical order count attributed to that category. |
| merchandise_value_brl | Aggregated merchandise value in BRL. |

## state_performance.csv

| Column | Meaning |
|---|---|
| state_code | Brazilian state abbreviation. |
| state_name | State or federal district name. |
| orders | Historical destination order count. |
| unique_customers | Distinct customers in the state aggregate. |
| latitude, longitude | Approximate state-capital coordinates used to place the map bubble. |
| merchandise_value_brl | Aggregated merchandise value in BRL. |
| freight_value_brl | Aggregated freight value in BRL. |
| order_share_pct | State orders as a percentage of all destination orders in the source snapshot. |

Unique customer counts in the map detail come from the supplied state aggregate and align with the distinct order count in this export. Coordinates are approximate capitals and must not be interpreted as exact delivery locations.
