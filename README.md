# Consumer 360: Retail Customer RFM Segmentation 🛒📊

An end-to-end Python, SQL, and Power BI analytics pipeline that transforms raw retail transactions into actionable customer insights. 

## 📝 Project Overview
The **Consumer 360** project is a complete data workflow designed to extract, store, and analyze retail sales data. By transitioning raw flat files into a relational database and applying RFM (Recency, Frequency, Monetary) modeling, this pipeline automatically segments customers into strategic categories (e.g., "Champions," "Loyal," "At Risk"). The project culminates in an interactive Power BI dashboard for business intelligence reporting.

## 🚀 Key Features
* **ETL Pipeline:** Python and SQLAlchemy ingest raw CSV data and securely load it into a PostgreSQL database.
* **Relational Database Management:** A structured PostgreSQL schema replaces flat files for robust, scalable data storage.
* **RFM Customer Segmentation:** A Python analytics engine calculates Recency, Frequency, and Monetary metrics to categorize users into actionable groups.
* **Business Intelligence:** An interactive Power BI dashboard visualizes the segments, enabling stakeholders to track retention and purchasing trends.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Libraries:** Pandas, SQLAlchemy, psycopg2, datetime
* **Database:** PostgreSQL
* **Visualization:** Microsoft Power BI

## 📂 Repository Structure
* `retail_sales_dataset.csv`: The raw transactional dataset.
* `consumer360.sql`: SQL script containing the table schema for the database.
* `loader.py`: The ETL script that connects to PostgreSQL and loads the raw CSV data.
* `analysis.py`: The analytics engine that pulls data from the database, performs RFM calculations, and assigns customer segments.
* `rfm_analysis_results.csv`: The final, exported dataset containing customer scores and segment labels.
* `consumer360.pbix`: The interactive Power BI dashboard file.

## ⚙️ Setup and Installation

**1. Clone the repository**
```bash
git clone [https://github.com/yourusername/consumer-360.git](https://github.com/yourusername/consumer-360.git)
cd consumer-360
