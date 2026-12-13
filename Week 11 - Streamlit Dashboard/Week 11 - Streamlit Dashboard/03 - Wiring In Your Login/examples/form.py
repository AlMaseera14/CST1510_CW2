import streamlit as st
with st.form("student_form"):
    name = st.text_input("Enter your name:")
    course = st.text_input("Enter your course:")

    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"Welcome {name}! You are studying {course}.")