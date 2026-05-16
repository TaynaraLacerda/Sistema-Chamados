import streamlit as st
st.title("Sistema de Chamados")
#Criar lista de chamados
if "Chamados" not in st.session_state:
    st.session_state.chamados = []

#Abrir chamado
st.subheader("Abrir chamado")
titulo=st.text_input("Título do Chamado")
descricao=st.text_area("Descrição de serviço")

#Botão
if st.button("Abrir chamado"):
    if titulo != "" and descricao != "":
        
        chamado = {
            "titulo": titulo,
            "descricao": descricao,
            "status": "Aberto"
        }
        st.session_state.chamados.append(chamado)
        st.success("Chamado aberto com sucesso")
