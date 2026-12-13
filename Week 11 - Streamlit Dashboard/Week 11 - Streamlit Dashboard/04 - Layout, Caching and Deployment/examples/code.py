import streamlit as st
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Students", 100)
with col2:
    st.metric("Average Grade", 67)

import pandas as pd

st.set_page_config(page_title="Student Dashboard")

data = pd.DataFrame({
    "Student": ["Maseera", "Kulsum", "Akshra", "Priyansh"],
    "Marks": [85, 92, 78, 95]
})

st.bar_chart(data, x="Student", y="Marks")

st.title("Button Test")

st.button("Click right")
st.button("Click left")

import time

@st.cache_data
def slow_load(n):
    time.sleep(1)
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)

st.write(df)

api_key = st.secrets["API_KEY"]
password = st.secrets["PASSWORD"]