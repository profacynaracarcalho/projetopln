import streamlit as st
from utils.styles import load_css

st.set_page_config(layout="wide")
st.markdown(load_css(), unsafe_allow_html=True)

st.markdown("""
<div style="
    background-color: #007BFF;
    padding: 15px;
    border-radius: 10px;
    color: white;
    font-size: 25px;
">
    📄 Assistente ABNT
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Upload
st.markdown("### Avalie seu artigo científico")
uploaded_file = st.file_uploader(
    "Clique para selecionar um arquivo",
    type=["pdf", "docx", "txt"]
)

st.markdown("---")

# Texto
st.markdown("### 📝 Texto do artigo")
texto = st.text_area(
    "Cole aqui o conteúdo completo do seu artigo científico...",
    height=250
)

st.caption(f"{len(texto)} caracteres")

# Botão
if st.button("✨ Analisar Artigo", use_container_width=True):

    if uploaded_file is None and texto.strip() == "":
        st.warning("Por favor, envie um arquivo ou cole o texto.")
    else:
        st.success("Artigo enviado!")

        # salva no session_state
        st.session_state["texto"] = texto
        st.session_state["analisado"] = True

        st.switch_page("pages/main.pyresultado.py")