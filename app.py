import streamlit as st
import pandas as pd
import snowflake.connector

# Page configuration
st.set_page_config(
    page_title="Sales Dashboard",
    layout="wide"
)

# Snowflake connection
conn = snowflake.connector.connect(
    account=st.secrets["account"],
    user=st.secrets["user"],
    password=st.secrets["password"],
    warehouse=st.secrets["warehouse"],
    database=st.secrets["database"],
    schema=st.secrets["schema"]
)

query = """
SELECT
    Outlet_id,
    SUM(Sales_amt) AS TOTAL_SALES
FROM FACT_SALES
GROUP BY Outlet_id
ORDER BY TOTAL_SALES DESC
LIMIT 10
"""

df = pd.read_sql(query, conn)

st.title("Sales Dashboard")

st.metric(
    "Total Sales",
    f"{df['TOTAL_SALES'].sum():,.2f}"
)

st.subheader("Top 10 Outlets")

st.bar_chart(
    df.set_index("OUTLET_ID")["TOTAL_SALES"]
)

st.subheader("Sales Details")
st.dataframe(df, use_container_width=True)

conn.close()
