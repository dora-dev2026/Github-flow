import streamlit as st

st.set_page_config(
    page_title="Dora Production Demo",
    page_icon="🚀",
)

st.title("🚀 Dora Production Demo - Version 2")
st.write("A simple Streamlit app for learning a production GitHub workflow.")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}! 👋")

st.divider()


st.write("Version: 2.0")
st.write("🚀 This update was developed by Bhim.")
