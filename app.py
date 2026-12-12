import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Customer Churn Analytics", page_icon="📉", layout="wide")

st.title("📉 Customer Churn Analytics Dashboard")
st.caption("Explore customer retention patterns, subscription trends, and revenue at risk.")

DATA_PATH = Path(__file__).parent / "data" / "customer_churn.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["MonthlyCharges"] = pd.to_numeric(df["MonthlyCharges"], errors="coerce")
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TenureMonths"] = pd.to_numeric(df["TenureMonths"], errors="coerce")
    return df.dropna(subset=["MonthlyCharges", "TenureMonths", "Churn"])

df = load_data()

st.sidebar.header("Filter customers")
contracts = st.sidebar.multiselect("Contract type", sorted(df["Contract"].unique()), default=sorted(df["Contract"].unique()))
internet = st.sidebar.multiselect("Internet service", sorted(df["InternetService"].unique()), default=sorted(df["InternetService"].unique()))
churn_choice = st.sidebar.selectbox("Customer status", ["All", "Churned", "Stayed"])

filtered = df[df["Contract"].isin(contracts) & df["InternetService"].isin(internet)].copy()
if churn_choice == "Churned":
    filtered = filtered[filtered["Churn"] == "Yes"]
elif churn_choice == "Stayed":
    filtered = filtered[filtered["Churn"] == "No"]

if filtered.empty:
    st.warning("No customers match these filters. Change the selections in the sidebar.")
    st.stop()

total_customers = len(filtered)
churned = int((filtered["Churn"] == "Yes").sum())
churn_rate = churned / total_customers * 100 if total_customers else 0
revenue_at_risk = filtered.loc[filtered["Churn"] == "Yes", "MonthlyCharges"].sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Customers", f"{total_customers:,}")
c2.metric("Churned customers", f"{churned:,}")
c3.metric("Churn rate", f"{churn_rate:.1f}%")
c4.metric("Monthly revenue at risk", f"₹{revenue_at_risk:,.0f}")

st.divider()
left, right = st.columns(2)

with left:
    st.subheader("Churn by contract type")
    contract_summary = filtered.groupby(["Contract", "Churn"]).size().reset_index(name="Customers")
    fig_contract = px.bar(contract_summary, x="Contract", y="Customers", color="Churn",
                          barmode="group", text_auto=True,
                          color_discrete_map={"Yes": "#E76F51", "No": "#2A9D8F"})
    st.plotly_chart(fig_contract, use_container_width=True)

with right:
    st.subheader("Customer distribution by internet service")
    internet_summary = filtered.groupby(["InternetService", "Churn"]).size().reset_index(name="Customers")
    fig_internet = px.bar(internet_summary, x="InternetService", y="Customers", color="Churn",
                          barmode="stack", text_auto=True,
                          color_discrete_map={"Yes": "#E76F51", "No": "#2A9D8F"})
    st.plotly_chart(fig_internet, use_container_width=True)

left2, right2 = st.columns(2)
with left2:
    st.subheader("Monthly charges by customer status")
    fig_charges = px.box(filtered, x="Churn", y="MonthlyCharges", color="Churn",
                         labels={"Churn": "Churned (Yes/No)", "MonthlyCharges": "Monthly charges (₹)"},
                         color_discrete_map={"Yes": "#E76F51", "No": "#2A9D8F"})
    st.plotly_chart(fig_charges, use_container_width=True)

with right2:
    st.subheader("Tenure distribution")
    fig_tenure = px.histogram(filtered, x="TenureMonths", color="Churn", nbins=12,
                              barmode="overlay", opacity=0.75,
                              labels={"TenureMonths": "Tenure (months)"},
                              color_discrete_map={"Yes": "#E76F51", "No": "#2A9D8F"})
    st.plotly_chart(fig_tenure, use_container_width=True)

st.subheader("Customer records")
st.dataframe(filtered, use_container_width=True, hide_index=True)
csv_data = filtered.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download filtered customer data", csv_data,
                   file_name="filtered_customer_churn.csv", mime="text/csv")

st.info("Note: This repository includes a small illustrative sample dataset for demonstrating dashboard functionality. It is not a real company's customer data.")
