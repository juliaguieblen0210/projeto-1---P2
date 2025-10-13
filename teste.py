import streamlit as st

st.write("Alô mundo")
st.title("Meu programa")

nome = st.text_input("Digite o seu nome:")
if nome: 
    st.wrtite(nome.upper())

idade = st.number_input("Digite sua idade:")
if idade < 18:
   st.write("Você é uma criança.")
if idade > 65: 
   st.write("Você é idoso") 
else:
   st.write("Você é adulto") 
    
st.write("Qual é o seu gênero? 1 para homem, 2 para mulher e 3 para outro")
gênero = st.text_input("Digite o número da sua opção")
if gênero == 1:
  st. write("Você é um homem")
if gênero == 2:
  st.write("Você é uma mulher")
if gênero == 3:
  st.write("Outro")
