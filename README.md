# Customer Segmentation Pipeline

## Overview

This project uses Machine Learning to segment customers based on their purchasing behavior. The system generates customer data, applies K-Means clustering to group similar customers, exposes results through a FastAPI service, and visualizes insights using a Streamlit dashboard.

---

## Features

* Generate synthetic customer data
* Perform customer segmentation using K-Means Clustering
* Save trained model and scaler using Joblib
* FastAPI endpoints for segment information
* Interactive Streamlit dashboard
* Customer segment visualization and analytics

---

## Project Structure

```text
customer_segmentation/
│
├── api/
│   └── app.py
│
├── data/
│   ├── customers.csv
│   └── customers_segmented.csv
│
├── models/
│   ├── segmentation.py
│   ├── kmeans.pkl
│   └── scaler.pkl
│
├── dashboard.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* FastAPI
* Streamlit
* Plotly
* Joblib

---

## Machine Learning Workflow

1. Generate customer data
2. Select customer behavior features
3. Scale data using StandardScaler
4. Train K-Means clustering model
5. Assign customer segments
6. Save model and scaler
7. Visualize results through dashboard

---

## Customer Features

The clustering model uses:

* Total Purchases
* Total Spent
* Page Views
* Clicks
* Discounts Used
* Days Active

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/customer-segmentation-pipeline.git
cd customer-segmentation-pipeline
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Generate Data

```bash
python data/generate_data.py
```

### Train Model

```bash
python models/segmentation.py
```

### Run API

```bash
uvicorn api.app:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

### Run Dashboard

```bash
python -m streamlit run dashboard.py
```

---

## API Endpoints

### Health Check

```http
GET /health
```

### Segment Distribution

```http
GET /segments
```

### Customer Prediction

```http
POST /segment
```

---

## Dashboard Insights

The dashboard provides:

* Customer dataset view
* Segment distribution chart
* Customer cluster visualization
* Segment analytics
* Customer behavior insights

---

## Future Improvements

* Real-time customer segmentation
* Marketing recommendation engine
* Customer lifetime value prediction
* Cloud deployment
* Automated retraining pipeline

---

## Author

Sneshinitha Reddy
