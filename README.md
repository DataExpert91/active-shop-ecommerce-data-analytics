# ActiveShop — E-commerce Data Analytics Project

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

![ActiveShop Dashboard](images/superset_dashboard.png)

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