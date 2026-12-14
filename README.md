# ActiveShop - E-commerce Data Analytics Project

An end-to-end data analytics project focused on e-commerce business performance, customer behavior, marketing effectiveness, and checkout conversion.

The project covers the complete analytics workflow — from raw data cleaning and SQL analysis to statistical testing, interactive dashboards, and business insights.

## Project Overview

ActiveShop is an e-commerce analytics project designed to explore business performance and identify opportunities for improvement through data.

The analysis focuses on:
- Sales performance and revenue trends
- Product and category profitability
- Customer behavior and loyalty
- Marketing channel effectiveness
- Delivery performance and customer satisfaction
- Promotional campaign performance
- A/B testing of checkout page variants

## Tools & Technologies

- **Python:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Databases:** PostgreSQL
- **SQL:** Joins, CTEs, aggregations, window functions, analytical views
- **BI & Dashboards:** Apache Superset, Streamlit
- **Development:** Jupyter Notebook, VS Code, Git, GitHub, Docker

## Project Workflow

### 1. Data Cleaning & Preparation
- Audited five raw datasets.
- Identified and handled duplicates, missing values, invalid values, and data inconsistencies.
- Prepared cleaned datasets for further analysis.
- Validated relationships between datasets.

### 2. SQL Analysis
- Designed a relational database with five tables and foreign key relationships.
- Loaded cleaned data into PostgreSQL.
- Performed business and customer analysis using SQL.
- Created analytical queries and a consolidated database view.

### 3. Python Data Analysis
- Conducted exploratory data analysis using Pandas.
- Analyzed sales, products, regions, marketing channels, customers, and promotions.
- Identified business trends and opportunities.
- Created visualizations using Matplotlib and Seaborn.

### 4. Statistical Analysis & A/B Testing
- Compared two checkout page variants.
- Calculated conversion rates for both groups.
- Applied a two-proportion Z-test.
- Evaluated statistical significance and calculated a 95% confidence interval.

### 5. Interactive Dashboards
- Built a multi-page Streamlit application.
- Created an interactive business dashboard in Apache Superset.
- Visualized KPIs, revenue trends, category performance, regional sales, and marketing conversion rates.

## Key Business Questions

- Which months generate the highest and lowest revenue?
- Which product categories generate the most revenue and profit?
- Which products are the best and worst performers?
- Which regions contribute the most to revenue?
- Which marketing channels have the highest conversion rates?
- How does customer loyalty relate to purchasing behavior?
- Does delivery time affect customer ratings?
- How effective are promotional campaigns?
- Does the new checkout page improve conversion?

## Dashboard Preview

### Apache Superset Dashboard

![ActiveShop Dashboard](images/superset/superset_dashboard.png)

### Streamlit Application

Explore the interactive multi-page dashboard:

[Open ActiveShop Streamlit App](https://active-shop-ecommerce-data-analytics.streamlit.app/)

## Repository Structure

```text
final-project/
│
├── app/
│   ├── pages/
│   ├── utils/
│   └── home.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── images/
│
├── notebooks/
│   ├── 01_data_audit_and_cleaning.ipynb
│   └── 02_python_pandas_analysis.ipynb
│
├── sql/
│   ├── schema.sql
│   └── sql_analysis.sql
│
├── .gitignore
├── requirements.txt
└── README.md

```

## Key Takeaways

This project demonstrates practical skills in data cleaning, relational database design, SQL analysis, Python-based data analysis, statistical testing, and dashboard development.

The goal was not only to analyze data, but also to translate analytical findings into actionable business insights.

## Data Description

The project uses five CSV datasets representing different aspects of an e-commerce business. Together, they provide information about customers, products, website sessions, orders, and individual order items.

The cleaned datasets contain **25,376 records** in total.

| Dataset | Records | Description |
|---|---:|---|
| `customers.csv` | 2,000 | Customer information, including age, city, and signup date. |
| `products.csv` | 48 | Product information, including categories and pricing. |
| `sessions.csv` | 12,000 | Website session data, including marketing channels, devices, and conversion events. |
| `orders.csv` | 3,918 | Order information, including dates, amounts, discounts, payment methods, and delivery details. |
| `order_items.csv` | 7,410 | Individual items within orders, including product IDs, quantities, and prices. |

### Data Organization

The repository contains two data directories:

- `data/raw/` — original datasets before cleaning.
- `data/processed/` — cleaned datasets used for further analysis.

The datasets are connected through customer IDs, order IDs, and product IDs, allowing analysis across customers, products, sales, and marketing activities.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/DataExpert91/active-shop-ecommerce-data-analytics.git
cd active-shop-ecommerce-data-analytics
```

### 2. Set Up the Python Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Explore the Jupyter Notebooks

The project includes Jupyter Notebooks with data cleaning, exploratory data analysis, and statistical analysis.

Open the project in Visual Studio Code, navigate to the `notebooks/` directory, and open the `.ipynb` files.

Select the Python environment created in Step 2 as the notebook kernel. You can then run the notebook cells individually or execute the entire notebook to explore the analysis and visualizations.

### 4. Explore the Python Application

The Streamlit application source code is located in the `app/` directory.

To run the application locally:

```bash
streamlit run app/home.py
```

### 5. Explore the SQL Analysis

SQL scripts are available in the `sql/` directory:

- `schema.sql` — database schema and table relationships.
- `sql_analysis.sql` — SQL queries used for business and performance analysis.

These scripts can be reviewed and executed using a PostgreSQL client such as DBeaver.

### 6. Access the Online Dashboard

You can also explore the deployed application without installing anything:

[Open ActiveShop Streamlit App](https://active-shop-ecommerce-data-analytics.streamlit.app/)

## Key Results

The analysis of ActiveShop's sales, customers, products, and marketing performance revealed several important findings.

### Sales Performance
- Total revenue from delivered orders reached **€1,393,474.62** across **3,588 delivered orders**.
- The average order value (AOV) was **€388.37**.
- December was the strongest sales month, generating **€175,762.21**, while January was the weakest, with **€92,807.24**.

### Product and Category Performance
- **Apparel** generated the highest revenue (**€362,576.59**) and gross profit (**€137,958.26**).
- **Footwear** had the highest gross margin at **38.37%**, despite generating the lowest category revenue.
- **Accessories** had the lowest gross margin at **34.54%**, indicating potential opportunities to improve profitability.
- **Pulse Leggings Basic** was the top-performing product, generating **€69,362.67** in revenue.

### Regional and Marketing Performance
- The **South** region generated the highest revenue (**€349,024.75**), while the **Far East** had the lowest (**€164,864.82**).
- **Email** achieved the highest conversion rate at **38.93%**, followed by **Referral** at **36.29%**.
- **Organic** generated the highest number of conversions (**1,092**) and the highest channel revenue (**€395,001.13**).
- **Social** had the lowest conversion rate among the main marketing channels at **27.92%**.

### Customer Behavior and Promotions
- Gold customers generated the highest revenue per customer (**€902.88**) and had the highest average number of orders per customer (**2.42**).
- The top 10 customers contributed only **2.24%** of total revenue, indicating that revenue was distributed across a relatively broad customer base.
- Orders without promo codes had a higher average order value (**€425.18**) than orders using promotions.
- The **LOYAL20** promotion had the lowest average order value among the analyzed promo codes (**€309.57**).

### Delivery Performance
- The Pearson correlation between delivery time and customer rating was **-0.144**, indicating a weak negative linear relationship.
- Orders delivered within 1–4 days received relatively stable ratings, while longer delivery times were associated with lower average ratings.
- This relationship does not establish that delivery time directly causes lower customer satisfaction.

### A/B Testing
- Group A (old checkout page) achieved a conversion rate of **29.03%**.
- Group B (new checkout page) achieved a conversion rate of **37.58%**.
- The new checkout page improved conversion by **8.55 percentage points**.
- The difference was statistically significant (**p-value: 0.000051**), with a 95% confidence interval of **[4.43%, 12.66%]**.

## Business Recommendations

Based on the analysis, the following actions could help improve ActiveShop's business performance:

1. **Optimize Marketing Channel Performance**
   - Continue developing Email and Referral campaigns due to their high conversion rates.
   - Maintain Organic as an important acquisition channel because it generates the highest number of conversions and channel revenue.
   - Investigate the reasons behind the lower Social conversion rate and test improvements to campaign targeting and content.

2. **Review Promotional Discount Strategy**
   - Reassess the conditions of the LOYAL20 promotion, which has the lowest average order value among the analyzed promo codes.
   - Consider introducing a minimum order value for this discount.
   - Evaluate promotional effectiveness using both revenue and gross profit to avoid reducing profitability.

3. **Improve Regional Sales Performance**
   - Investigate the factors contributing to the strong performance of the South region.
   - Identify successful marketing and sales practices that could be adapted in regions with lower revenue, particularly the Far East.

4. **Strengthen Customer Retention**
   - Focus on retaining Gold customers, who generate the highest revenue per customer and place more orders on average.
   - Encourage repeat purchases among Bronze and Silver customers through targeted campaigns and relevant offers.
   - Monitor customer purchasing behavior to evaluate the effectiveness of retention activities.

5. **Improve Delivery Performance**
   - Investigate operational factors behind longer delivery times, particularly orders taking more than four days.
   - Monitor delivery performance together with customer ratings to identify potential service quality issues.

6. **Consider Implementing the New Checkout Page**
   - The A/B test showed a statistically significant improvement in conversion for Group B.
   - Consider implementing the new checkout page for all users and continue monitoring conversion rates after deployment.

   ## Project Screenshots

### Streamlit Application

| Overview | Sales |
|---|---|
| ![Overview](images/streamlit/overview.png) | ![Sales](images/streamlit/sales.png) |

| Customers & Marketing | A/B Test |
|---|---|
| ![Customers and Marketing](images/streamlit/customers_marketing.png) | ![A/B Test](images/streamlit/ab_test.png) |

### Apache Superset Dashboard

![Apache Superset Dashboard](images/superset/superset_dashboard.png)

### Python Data Analysis

| Monthly Revenue | Category Performance |
|---|---|
| ![Monthly Revenue](images/python_analysis/monthly_revenue.png) | ![Category Performance](images/python_analysis/category_performance.png) |

| Regional Revenue | Top 5 Products by Revenue |
|---|---|
| ![Regional Revenue](images/python_analysis/regional_revenue.png) | ![Top 5 Products](images/python_analysis/top_5_products_by_revenue.png) |
