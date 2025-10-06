import streamlit as st

st.write("Alô mundo")
st.title("Meu programa")

nome = st.text_input("Digite o seu nome:")
if nome: 
    st.wrtite(nome.upper())
