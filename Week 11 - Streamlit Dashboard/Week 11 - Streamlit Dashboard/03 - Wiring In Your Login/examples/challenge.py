import bcrypt
import streamlit as st

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    with st.form("register"):
        u = st.text_input("New username")
        p = st.text_input("New password", type="password")

        if st.form_submit_button("Register"):
            if u and p:
                st.session_state.users[u] = bcrypt.hashpw(
                    p.encode(), bcrypt.gensalt()
                )
                st.success("Registered successfully!")
            else:
                st.warning("Enter both username and password.")

    with st.form("login"):
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")

        if st.form_submit_button("Log in"):
            hashed = st.session_state.users.get(u)

            if hashed is not None and bcrypt.checkpw(p.encode(), hashed):
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Incorrect username or password.")

    st.stop()

st.title("Protected Page")
st.write("You are logged in!")