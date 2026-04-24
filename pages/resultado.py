import streamlit as st
from utils.styles import load_css

st.set_page_config(layout="wide")
st.markdown(load_css(), unsafe_allow_html=True)

# Verificação
if "analisado" not in st.session_state:
    st.warning("⚠ Nenhum artigo analisado ainda.")
    st.stop()

# =========================
# RESULTADO GERAL
# =========================
col1, col2 = st.columns([3,1])

with col1:
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.markdown("### ✅ Análise Concluída")
    st.write("Conformidade com normas ABNT")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="main-card score-box">55%<br><span style="font-size:14px;">Necessita Revisão</span></div>', unsafe_allow_html=True)

# =========================
# INDICADORES
# =========================
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown('<div class="small-box">✔ 8<br>Aprovados</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="small-box">⚠ 5<br>Avisos</div>', unsafe_allow_html=True)

with c3:
    st.markdown('<div class="small-box">❌ 4<br>Reprovados</div>', unsafe_allow_html=True)

st.markdown("---")

# =========================
# ESTRUTURA
# =========================
st.markdown('<div class="header-gradient">📘 Estrutura do Artigo - NBR 6022</div>', unsafe_allow_html=True)

st.markdown('<div class="success">✔ Título adequado</div>', unsafe_allow_html=True)

st.markdown("""
<div class="error">
❌ Resumo ausente<br>
💡 Sugestão: Inclua um resumo com até 250 palavras
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="success">✔ Palavras-chave presentes</div>', unsafe_allow_html=True)

st.markdown("""
<div class="warning">
⚠ Introdução incompleta<br>
💡 Sugestão: contextualize melhor o problema
</div>
""", unsafe_allow_html=True)

# =========================
# BOTÃO VOLTAR
# =========================
if st.button("🔙 Analisar outro artigo"):
    st.session_state.clear()
    st.switch_page("pages/up_artigo.py")