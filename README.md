# Business Analytics Dashboard

## Overview

This project is a **full-stack business analytics dashboard** built to analyze orders, products, and customer data.
It processes raw datasets, performs data cleaning and analysis, and exposes the results through a **FastAPI backend**.
A **simple frontend dashboard (HTML, CSS, JavaScript)** consumes the API and visualizes insights using **Chart.js**.

The dashboard provides insights such as:

* Monthly revenue trends
* Revenue by product category
* Regional revenue distribution
* Top customers based on total spend

---
## Dataset Generation
The datasets used in this project were synthetically generated using Python in Google Colab.
This was done to simulate a realistic business environment containing customers, orders, and products data.

The generated datasets include:

customers.csv – customer details such as customer ID, name, email, region, and signup date

orders.csv – order information including order ID, customer ID, product, order date, amount, and status

products.csv – product catalog containing product IDs, categories, and product names

# Project Structure

```
assignment_project
│
├── backend
│   └── api.py                # FastAPI backend
│   └── requirements.txt
├── data
│   ├── raw                   # Raw datasets
│   │   ├── customers.csv
│   │   ├── orders.csv
│   │   └── products.csv
│   │
│   └── processed             # Cleaned & aggregated datasets
│       ├── monthly_revenue.csv
│       ├── category_performance.csv
│       ├── regional_analysis.csv
│       └── top_customers.csv       
|       ├── customers_clean.csv
│       └── orders_clean.csv
|
│
├── frontend
│   ├── index.html            # Dashboard UI
│   ├── script.js             # API calls + charts
│   └── style.css             # Styling
│
├── clean_data.py             # Data cleaning pipeline
├── analyze.py                # Data analysis / aggregation
│
└── README.md
```

---

# Setup Instructions

## 1. Clone or Download the Project

```
git clone <repository-url>
cd assignment_project
```

---

# 2. Install Dependencies

Make sure Python 3.9+ is installed.

```
pip install -r requirements.txt
```

Dependencies used:

* FastAPI
* Uvicorn
* Pandas
* Chart.js (frontend)

---

# 3. Data Processing

Run the cleaning and analysis scripts to generate processed datasets.

```
python clean_data.py
python analyze.py
```

These scripts will generate files in:

```
data/processed/
```

---

# 4. Run Backend API

Start the FastAPI server:

```
uvicorn backend.api:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

Example endpoints:

```
/health
/api/revenue
/api/categories
/api/regions
/api/top-customers
```

---

# 5. Run Frontend Dashboard

Open the frontend using a simple HTTP server.

Example using Python:

```
cd frontend
python -m http.server 5500 --bind 127.0.0.1
```

Then open:

```
http://localhost:5500
```

The dashboard will fetch data from the backend APIs and display charts.

---

# Dashboard Features

### Revenue Trend

Line chart showing monthly revenue.

### Category Performance

Bar chart showing revenue per product category.

### Regional Revenue

Bar chart showing revenue distribution across regions.

### Top Customers Table

Displays customers with the highest spending.

---

# Bonus Features Implemented

### 1. Revenue Date Filter

Users can filter the revenue chart using:

* Start Month
* End Year

### 2. Customer Search

Search box allows filtering customers by name.


# Assumptions Made

* Input datasets contain valid columns such as customer_id, product_id, order_date.
* Missing or invalid dates are handled during the cleaning phase.
* Duplicate records are removed during preprocessing.
* Processed datasets are stored as CSV files and loaded directly by the API.

---

# Tech Stack

Backend:

* FastAPI
* Python
* Pandas

Frontend:

* HTML
* CSS
* JavaScript
* Chart.js


---

# Future Improvements

* Add authentication for API endpoints
* Dockerize backend service
* Deploy dashboard to cloud
* Add more advanced analytics (customer segmentation, forecasting)

---

# Author

Smriti Sinha
