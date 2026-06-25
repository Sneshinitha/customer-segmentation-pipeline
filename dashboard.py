import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("Customer Segmentation Dashboard")

# Read data
df = pd.read_csv("data/customers_segmented.csv")

# Show data
st.subheader("Customer Data")
st.dataframe(df)

# Segment counts
st.subheader("Customer Segment Distribution")

segment_counts = df["segment_name"].value_counts()

fig = px.bar(
    x=segment_counts.index,
    y=segment_counts.values,
    labels={
        "x": "Segment",
        "y": "Number of Customers"
    },
    title="Customers per Segment"
)

st.plotly_chart(fig)

# Scatter Plot
st.subheader("Customer Clusters")

fig2 = px.scatter(
    df,
    x="total_spent",
    y="total_purchases",
    color="segment_name",
    hover_data=["customer_id"]
)

st.plotly_chart(fig2)