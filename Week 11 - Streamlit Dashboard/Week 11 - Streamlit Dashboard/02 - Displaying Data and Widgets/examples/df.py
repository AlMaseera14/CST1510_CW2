import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Maseera", "akshra","kulsum"],
    "age": [18,17,17],
    "course": ["DATA SCIENCE", "AI", "COMPUTER SCIENCE"],
})
st.dataframe(df)
st.write(df.columns)

df["flagged"] = df["age"] < 18

flagged_count = df["flagged"].sum()

st.metric("Flagged rows", flagged_count)

if flagged_count == 0:
    st.success("No flagged rows!")
else:
    st.warning("Some rows are flagged!")

threshold = st.slider("Choose minimum age:", 0, 30, 18)

filtered_df = df[df["age"] > threshold]

st.write("Filtered DataFrame:")
st.dataframe(filtered_df)

search = st.text_input("Search name:")

filtered_df = df[df["name"].str.lower() == search.lower()]

st.dataframe(filtered_df)

# your code here

options = ["all"] + sorted(df["course"].unique())

chosen = st.selectbox("Course", options)

min_age = st.slider("Minimum age", 0, 30, 17)

if chosen == "all":
    filtered = df[df["age"] >= min_age]
else:
    filtered = df[(df["course"] == chosen) & (df["age"] >= min_age)]

st.metric("Matching students", len(filtered))

st.dataframe(filtered)