# 📉 Customer Churn Analytics Dashboard

A Python and Streamlit dashboard for exploring customer churn patterns, subscription trends, and monthly revenue at risk.

## Features
- Filter customers by contract, internet service, and customer status.
- View customer count, churned customers, churn rate, and monthly revenue at risk.
- Compare churn across contract types and internet services.
- Explore monthly charges and customer tenure.
- View customer records and download filtered data as CSV.

## Technologies
- Python
- Streamlit
- Pandas
- Plotly

## Project structure
```text
Customer-Churn-Analytics-Dashboard/
├── data/
│   └── customer_churn.csv
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Run locally (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Then open the local URL shown in the terminal (usually http://localhost:8501).

## Dataset note
The included CSV is a small illustrative sample dataset created for this project. It does not contain real customer information and should not be treated as representative business data.

## Author
Keerthi Priya Konduru
