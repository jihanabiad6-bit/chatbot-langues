import streamlit as st
from src.router import answer

st.title("Coach de langues")
if msg := st.chat_input("Écrivez ici..."):
    st.chat_message("user").write(msg)
    st.chat_message("assistant").write(answer(msg, "English"))
