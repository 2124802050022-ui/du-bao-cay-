import streamlit as st

st.title("Demo Web Bằng Streamlit")

name = st.text_input("Nhập tên của bạn:")
if st.button("Chào bạn"):
    st.success(f"Xin chào {name}!")
