import streamlit as st
from utils.styles import load_css


# INTERFACE 
# Configuração da página


st.set_page_config(page_title="Assistente ABNT", layout="wide")

st.markdown(load_css(), unsafe_allow_html=True)

st.markdown("""
<div style= "
    background-color: #007BFF;
    padding: 15px;
    border-radius: 10px;
    color: white;
    font-size: 25px;
">
    📄 Assistente ABNT

    Sistema inteligente de avaliação de artigos científicos
</div>
""" , unsafe_allow_html=True)


st.markdown("---")

st.info("👈 Use o menu lateral para navegar entre as páginas")