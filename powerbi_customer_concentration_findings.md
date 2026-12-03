# Customer concentration and quiet-customer snapshot

## Business question
How much merchandise value comes from the top 10% of customers, and how many customers had no order in the final 90 days of the observed history?

## Findings
- 96,096 unique customers contributed R$13,591,643.70 in merchandise value (item prices; freight excluded).
- The top 9,610 customers by merchandise value contributed R$5,623,343.29, or 41.37% of total merchandise value.
- 2,997 customers placed more than one order (3.12%).
- 86,684 customers (90.21%) had no purchase in the 90 days before the dataset’s final order date, 2018-10-17.

## Interpretation
Customer value is concentrated: roughly two fifths of merchandise value came from the top decile. Repeat ordering is uncommon in this dataset. The 90-day quiet measure is a historical inactivity flag, not a current churn prediction; the source history ends in 2018 and does not establish why customers stopped ordering.

## Power BI files
- `powerbi_customer_concentration.csv` contains one row per customer with state, order count, merchandise value, last purchase, recency, top-decile flag and historical quiet-90-day flag.
- `powerbi_customer_concentration_kpis.csv` contains the summary metrics and their definitions.

Import the detailed CSV into Power BI Desktop, relate it to the customer dimension on `customer_unique_id` if the model uses that key, and build cards for top-decile revenue share, repeat-customer share and historical quiet share. Use a bar chart for merchandise value by customer decile or state, and a table for the highest-value customers. Keep the date cutoff visible in the page title or subtitle.

## Source and method
Customer IDs were grouped using Olist `customer_unique_id`; order revenue was summed from order-item `price`. The top decile is the first ceiling(10% of distinct customers) after ranking by customer merchandise value. Days of inactivity are counted from each customer's last order to the maximum order purchase timestamp in the source. Freight is excluded from customer revenue.
