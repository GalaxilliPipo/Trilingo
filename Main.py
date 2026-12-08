import streamlit as st

import unicodedata

def NormalizarTexto(Texto: str) -> str:
    SemAcento = "".join(
        Char for Char in unicodedata.normalize("NFD", Texto)
        if not unicodedata.combining(Char)
    )
    return SemAcento.casefold().strip()

st.set_page_config(
    page_title="Trilingo",
    page_icon="./Assets/Icon.png",
    layout="wide"
)

# Cabeçalho distribuído
ColEsquerda, ColCentro, ColDireita = st.columns([1, 2, 1])

with ColCentro:
    Cabecalho = st.columns([2, 1], vertical_alignment="center")
    with Cabecalho[0]:
        st.markdown("# Trilingo")
    with Cabecalho[1]:
        st.image("./Assets/Icon.png", width=100)
    st.subheader("Bem vindo ao Trilingo! Aqui você aprenderá muitos idiomas!")

st.divider()

# Cards ocupando a largura toda da tela
Col1, Col2, Col3, Col4 = st.columns(4)
with Col1:
    with st.container(border=True):
        st.markdown("### Inglês")
        RespostaIngles1 = st.text_input("Fale uma frase em inglês.")
        if NormalizarTexto(RespostaIngles1) == "feijao com farinha" or NormalizarTexto(RespostaIngles1) == "feijao com farinha.":
            st.success("Parabéns, você sabe muito de inglês!")
        elif RespostaIngles1 == "":
            st.warning("Digite algo.")
        else:
            st.error("Não reconheci")
with Col2:
    with st.container(border=True):
        st.markdown("### Português Brasileiro")
        RespostaPTBR1 = st.text_input("Como se conjuga o verbo colorir na primeira pessoa singular no presente?")
        if RespostaPTBR1 == "":
            st.warning("Digite algo.")
        else:
            st.error("Errou")

with Col3:
    with st.container(border=True):
        st.markdown("### Português de Portugal")
        RespostaPTPT = st.text_input("Como se fala ”O menino levou uma vacina no bumbum“ em português de portugal?")
        if RespostaPTPT == "":
            st.warning("Digite algo.")
        elif NormalizarTexto(RespostaPTPT) == "o puto levou uma pica no rabo" or NormalizarTexto(RespostaPTPT) == "o puto levou uma pica no cu":
            st.success("Acertou!!!")
        elif NormalizarTexto(RespostaPTPT) == "o puto levou uma pica no rabo." or NormalizarTexto(RespostaPTPT) == "o puto levou uma pica no cu.":
            st.success("Acertou!!!")
        else:
            st.error("Errou")

with Col4:
    with st.container(border=True):
        st.markdown("### Chinês Simplificado")
        RespostaZHSP = st.text_input("Qual o nome do filme Ratatule(Filme do rato do caramba que não sei o nome) em chinês simplificado?")
        if RespostaZHSP == "":
            st.warning("Digite algo.")
        elif NormalizarTexto(RespostaZHSP) == "a mobilizacao geral da gastronomia" or NormalizarTexto(RespostaZHSP) == "a mobilizacao geral da gastronomia.":
            st.success("Você é um verdadeiro asiático!")
        else:
            st.error("Errou")
