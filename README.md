# Supply Chain 360 — Interactive Logistics Analytics

An interactive portfolio project that turns historical Brazilian ecommerce data into answers about order demand, delivery performance, product categories, customer feedback, and delivery destinations.

**[Open the interactive dashboard](https://pri-mej001.github.io/logistics/)** · [Browse the project files](https://github.com/pri-mej001/logistics)

![Supply Chain 360 dashboard preview](dashboard-preview.svg)

## Executive snapshot

| Business measure | Finding |
|---|---:|
| Orders in the dashboard | 99,441 |
| Orders recorded as delivered | 96,478 (97.02% of all orders) |
| On-time delivery | 91.89% of 96,470 eligible delivered orders |
| On-time deliveries in the monthly export | 88,644 |
| Busiest month | November 2017: 7,544 orders |
| Largest category by merchandise value | Health & Beauty: R$1,258,681.34 |
| Largest destination state | São Paulo: 41,746 orders (38.28%) |
| Average customer review | 4.09 / 5 |

The data is historical. Dashboard animation replays historical observations; it does not represent incoming live orders or current courier locations.

## Business questions and answers

### How many orders were placed and delivered?

The dashboard represents **99,441 unique orders**. **96,478** are marked delivered, equal to **97.02%** of all recorded orders. This is a historical completion measure, not a current service-level guarantee.

### What share of eligible deliveries arrived on time?

The monthly export records **88,644 on-time deliveries out of 96,470 eligible delivered orders**, or **91.89%**. Eight orders in the delivered KPI are not in the monthly on-time denominator because they do not have an eligible delivery-date observation. The dashboard omits months without valid on-time observations from the on-time trend.

### When was demand highest, and when should operations investigate service pressure?

**November 2017** had the most orders: **7,544**. Its on-time rate was **85.69%**, below the overall 91.89% benchmark. **March 2018** had the lowest observed monthly on-time rate, **78.64%**, with **7,211 orders** and **7,003 eligible deliveries**. These months are useful starting points for reviewing capacity, handoffs, and delivery execution; the aggregate data does not identify the cause of delays.

### Which product categories contribute the most merchandise value?

The ten-category export ranks merchandise value from item prices, excluding freight. Its leading five are:

| Category | Merchandise value | Orders |
|---|---:|---:|
| Health & Beauty | R$1,258,681.34 | 8,836 |
| Watches & Gifts | R$1,205,005.68 | 5,624 |
| Bed, Bath & Table | R$1,036,988.68 | 9,417 |
| Sports & Leisure | R$988,048.97 | 7,720 |
| Computers & Accessories | R$911,954.32 | 6,689 |

The category view can instead rank order counts. **Bed, Bath & Table** has the highest order count among these categories, even though **Health & Beauty** leads by value. The dashboard lets readers switch between sales value and order volume and choose the top five or ten categories.

### Where are most deliveries going?

The largest destination states are **São Paulo** with **41,746 orders (38.28%)**, **Rio de Janeiro** with **12,852 (13.42%)**, and **Minas Gerais** with **11,635 (11.66%)**. Together they account for **63.36%** of the orders represented in the state summary. Selecting a state on the map shows its order count, customer count, order share, merchandise value, freight value, and average merchandise value per order.

### What does customer feedback say about service quality?

The project reports an average review score of **4.09 / 5**; **14.69%** of recorded reviews are scores of 1 or 2. Late deliveries averaged **1.73 rating points lower** than on-time deliveries in the source analysis. This is an observed association, not proof that lateness alone caused lower ratings; product quality, seller performance, and other factors may also matter.

### How concentrated is customer value, and how common is repeat ordering?

In the supporting customer analysis, **96,096 customers** contributed **R$13,591,643.70** in merchandise value, excluding freight. The **9,610 highest-value customers** (the top decile) contributed **R$5,623,343.29**, or **41.37%** of merchandise value. **2,997 customers (3.12%)** placed more than one order.

**86,684 customers (90.21%)** had no purchase in the 90 days before the final order date in the source history, **17 October 2018**. This is a historical inactivity flag, not a current churn prediction; it does not explain why customers stopped ordering.

### How do monetary values change when the display currency changes?

Recorded payments, category merchandise values, and state merchandise and freight values are sourced in **Brazilian reais (BRL)**. The dashboard can display them in BRL, USD, NGN, EUR, or GBP. For other currencies it checks a current indicative Coinbase exchange quote every 60 seconds and converts the historical BRL totals using that quote. It does **not** reconstruct the exchange rate that applied on each transaction date. Order counts and percentages do not change with the currency selection.

## What the dashboard includes

- KPI cards with metric definitions and flip-to-explain interactions.
- Monthly orders and on-time rate charts, year filters, hover values, and historical playback.
- Category comparisons by merchandise value or order count.
- A color-themed Brazil destination map, ranked states, selectable locations, local analytics, and a reset control.
- A currency selector for payment, category, and state monetary values.
- Customer review context, project notes, and the Power BI screenshot preview.

## Questions that need more data

The current aggregates cannot show which carrier, seller, or fulfillment stage caused a delay; compare delivery performance by carrier or seller; explain cancellations and returns; provide state-by-state category or monthly trends; or forecast future demand and capacity. Those analyses need order-level operational data such as seller and carrier identifiers, handoff timestamps, cancellation and return reasons, and current order updates.

The map marks approximate state-capital locations. It does not contain delivery addresses, routes, or live courier positions. The customer analysis is a separate historical export and should not be interpreted as live customer status.

## Project files

| File | Purpose |
|---|---|
| `index.html` | Dashboard structure and page content. |
| `assets/css/dashboard.css` | Layout, colors, responsive styles, animations, and interaction states. |
| `assets/js/dashboard.js` | Charts, currency conversion, destination selection, category controls, and dashboard interactions. |
| `data/dashboard-data.js` | Generated data bundle loaded by the dashboard. |
| `data/monthly_metrics.csv` | Monthly order and eligible on-time delivery aggregates. |
| `data/category_metrics.csv` | Category order counts and merchandise values. |
| `data/state_performance.csv` | State order and value aggregates with approximate capital coordinates. |
| `scripts/build_dashboard_data.py` | Validates the aggregate CSV inputs and regenerates the JavaScript data bundle. |
| `docs/PYTHON_DATA_BUILDER.md` | Explains the Python data builder and its checks. |
| `docs/DATA_DICTIONARY.md` | Defines the aggregate CSV fields. |
| `dashboard-preview.svg` | Static image used in this README; the hosted page has the interactive dashboard. |
| `Screenshot 2026-11-17 205007.png` | Power BI screenshot preview. |
| `powerbi_customer_concentration.csv` and `powerbi_customer_concentration_kpis.csv` | Supporting customer analysis exports. |
| `powerbi_customer_concentration_findings.md` | Method and findings for customer concentration and historical inactivity. |

The dashboard runs in the browser; it does not require a server. The Python script is a data-preparation step, not a live data connector, and uses only Python's standard library.

## Rebuild the dashboard data

From the repository root, run:

```powershell
python scripts/build_dashboard_data.py
```

The script reads the three aggregate CSV files in `data/` and writes `data/dashboard-data.js`. When refreshing the dashboard, update the source CSVs and generated bundle together, then publish those changes to the repository.

See [the Python builder notes](docs/PYTHON_DATA_BUILDER.md) and [the data dictionary](docs/DATA_DICTIONARY.md).

## Data notes and limitations

- The interactive dashboard uses aggregate exports from historical Brazilian ecommerce activity, covering **September 2016 through October 2018**. The customer analysis uses a source history ending **17 October 2018**.
- Monthly on-time rate is on-time eligible deliveries divided by eligible delivered orders. Delivered totals and monthly eligible totals can differ when a delivered order has no valid delivery-date observation.
- Category merchandise values use item prices; freight is excluded. State summaries report merchandise and freight separately.
- The currency quote is indicative and current at the time of retrieval. Converted historical values are not historical exchange-rate accounting.
- Customer concentration, repeat ordering, and inactivity figures come from a separate supporting analysis export; they are not recalculated from the dashboard's three CSV files.
- The aggregated dashboard files do not contain names, delivery addresses, or order-level records. Review repository contents and access before adding confidential business or customer information.

The repository also links to a [full project release archive](https://github.com/pri-mej001/logistics/releases/download/v1.0.0/logistics-dropbox-2026-12-03.zip), which may contain the editable Power BI project and additional supporting materials.

