#Build a page with a text input, a button, and a `session_state` counter that
#increases every time the button is clicked — the input's current value
#should still show correctly after each click.

import streamlit as st

st.title("Topic 1 challenge:")
name = st.text_input("Name:")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)
