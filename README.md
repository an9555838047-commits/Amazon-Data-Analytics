# Amazon Sales Analytics | End-to-End Data Project

**From raw e-commerce transactions to actionable commercial insights**

Python · Pandas · MySQL · Power BI · SQL · Git

[Explore the repository](https://github.com/an9555838047-commits/Amazon-Data-Analytics) · [Dashboard file](Amazon_Sales_Dashboard.pbix) · [SQL analysis](Amazon%20data.sql)

---

## Executive Summary

This project explores an Amazon-style e-commerce dataset through a complete analytics workflow: data preparation in Python, analytical querying in MySQL, and interactive reporting in Power BI. The goal is to translate transaction-level records into a clear picture of sales performance, customer ordering patterns, fulfilment outcomes, and opportunities for growth.

**Business questions addressed**
- How much revenue do orders generate, and how does it change by month?
- Which products and categories contribute most to sales?
- Where is order demand concentrated?
- What do delivery, cancellation, and return statuses suggest about operational performance?
- Which changes should the business investigate first?

> **Data context:** The cleaned dataset contains 700 rows. This is a portfolio/training analysis, not a claim about Amazon's actual commercial performance. Revenue is modelled from the available quantity, unit price, and discount fields.

## Analytics Workflow

1. **Prepare:** Inspect and clean the source dataset with Python and pandas.
2. **Store:** Import the cleaned CSV into a MySQL table.
3. **Analyze:** Write SQL queries for sales, status, payment, product, and geographic patterns.
4. **Visualize:** Build an interactive Power BI sales dashboard with reusable DAX measures.
5. **Recommend:** Prioritize growth opportunities suggested by the observed results.

## Dashboard & KPIs

| Business view | Analysis |
| --- | --- |
| Executive KPIs | Total Revenue, Total Orders, Average Order Value, Delivered Orders % |
| Trend analysis | Monthly Revenue Trend |
| Merchandise performance | Top 10 Products by Revenue, Sales by Category |
| Geographic demand | Orders by City |
| Commerce operations | Order Status Distribution and Payment Method Preference |

**Revenue calculation**

`Revenue = Quantity × Unit Price × (1 − Discount % / 100)`

**Metric definition:** Total Orders counts distinct `order_id` values. AOV = Total Revenue ÷ Total Orders. Depending on the intended business definition, cancelled/returned orders may need to be excluded from realized revenue and its corresponding order denominator.

## Dashboard Preview

<!-- Save an image of the completed Power BI dashboard to the screenshots folder. -->

![Power BI dashboard preview](screenshots/power-bi-dashboard.png)

*Screenshot placeholder: add `screenshots/power-bi-dashboard.png` to the repository to display your Power BI report here.*

<!-- Optional second screenshot of your browser-based commerce analytics interface:
![Commerce analytics preview](screenshots/commerce-analytics.png)
-->

## Five Priority Actions for Growth

The commerce dashboard presents ten candidate actions. The five below are selected as an initial management discussion list. The observations below are drawn from the supplied dashboard screenshot and should be refreshed when filters or source data change.

### **01 · Reduce Order Cancellations**

**Observation:** 56 of 700 selected orders are cancelled (8.0%).  
**Proposed direction:** Segment cancellations by product, city, payment method, and timing; establish the main causes before designing recovery interventions.

**My action / owner / target / expected impact:**  

> _Write your proposed initiative here._

<br>

### **02 · Recover Unavailable Orders**

**Observation:** 24 orders are marked unavailable.  
**Proposed direction:** Audit affected SKUs, stock accuracy, and replenishment rules before increasing demand through promotions.

**My action / owner / target / expected impact:**  

> _Write your proposed initiative here._

<br>

### **03 · Address Shipping Bottlenecks**

**Observation:** 65 orders are marked shipped in the dashboard snapshot.  
**Proposed direction:** Examine order age against promised delivery dates, then review carrier and fulfilment performance. A shipped status alone does not prove delay.

**My action / owner / target / expected impact:**  

> _Write your proposed initiative here._

<br>

### **04 · Investigate Product Returns**

**Observation:** 44 orders have returned status.  
**Proposed direction:** Identify return patterns by product and category; examine quality, listing accuracy, and customer expectations before selecting a remedy.

**My action / owner / target / expected impact:**  

> _Write your proposed initiative here._

<br>

### **05 · Strengthen the Leading Category**

**Observation:** Fashion represents 28.0% of the displayed discounted order value in the dashboard snapshot.  
**Proposed direction:** Protect availability of top sellers and test cross-sell bundles, while tracking margin rather than revenue alone.

**My action / owner / target / expected impact:**  

> _Write your proposed initiative here._

<br>

### Action Tracking Template

| Priority | Initiative / test | Owner | KPI & baseline | Target | Status |
| --- | --- | --- | --- | --- | --- |
| 01 | _Add your action_ | _TBD_ | Cancellation rate: 8.0%* | _TBD_ | Proposed |
| 02 | _Add your action_ | _TBD_ | Unavailable orders: 24* | _TBD_ | Proposed |
| 03 | _Add your action_ | _TBD_ | Shipped orders: 65* | _TBD_ | Proposed |
| 04 | _Add your action_ | _TBD_ | Returned orders: 44* | _TBD_ | Proposed |
| 05 | _Add your action_ | _TBD_ | Fashion value share: 28.0%* | _TBD_ | Proposed |

*_Screenshot-specific figures, not verified against a live dashboard refresh._

## Repository Contents

```text
Amazon-Data-Analytics/
├── Amazon data.sql                 # SQL analysis
├── Amazon_Cleaned_Data_3.csv       # Cleaned data export
├── Amazon_Sales_Dashboard.pbix     # Power BI report
├── cleaning_data.py               # Data-cleaning workflow
└── README.md                      # Project documentation
```

## Reproducing the Analysis

1. Review `cleaning_data.py` to understand the transformation steps.
2. Use `Amazon_Cleaned_Data_3.csv` as the prepared analysis dataset.
3. Import the cleaned data into MySQL and inspect the queries in `Amazon data.sql`.
4. Open `Amazon_Sales_Dashboard.pbix` in Power BI Desktop. If refreshing from the local database, update the data-source credentials and connection settings for your environment.
5. Validate field types, order counts, revenue definitions, and filters before interpreting the charts.

## Key Takeaway

The value of this project lies not only in building visualizations, but in connecting **data quality → analytical measures → operational questions → testable business actions**. The recommendations above are starting hypotheses to validate, not guaranteed revenue gains.

---

<div align="center">

**Created by Abhishek Kumar**  
*Data Analytics Portfolio Project*

