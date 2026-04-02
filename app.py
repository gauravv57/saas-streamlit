import streamlit as st

st.title("My SaaS Application")
st.write("This is a cloud-based app using Streamlit")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}, welcome to SaaS app!")
