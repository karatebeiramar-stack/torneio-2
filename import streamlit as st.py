import streamlit as st
from supabase import create_client

# 1. Configuração de Conexão (Substitui pelos teus dados do Supabase)
url = "TUA_URL_DO_SUPABASE"
key = "TUA_KEY_DO_SUPABASE"
supabase = create_client(url, key)

st.set_page_config(page_title="Gestão Desportiva Escolar", layout="wide")

# Menu Lateral
menu = st.sidebar.selectbox("Menu", ["Inscrição (Professor)", "Gestão (Coordenador)", "Calendário Público"])

# --- MÓDULO DO PROFESSOR ---
if menu == "Inscrição (Professor)":
    st.title("📝 Inscrição de Equipas/Turmas")
    with st.form("inscricao_form"):
        nome_eq = st.text_input("Nome da Equipa/Turma")
        ano = st.number_input("Ano de Escolaridade", 5, 12, 7)
        genero = st.radio("Género", ["Masculino", "Feminino", "Misto"])
        prof = st.text_input("Professor Responsável")
        
        if st.form_submit_button("Submeter Inscrição"):
            data = {"nome_equipa": nome_eq, "ano": ano, "genero": genero, "prof_responsavel": prof}
            supabase.table("equipas").insert(data).execute()
            st.success("Inscrição realizada com sucesso!")

# --- MÓDULO DO COORDENADOR ---
elif menu == "Gestão (Coordenador)":
    st.title("⚙️ Painel do Coordenador")
    
    st.subheader("Criar Novo Torneio")
    anos_selecionados = st.multiselect("Agrupar Anos de Escolaridade", [5,6,7,8,9,10,11,12])
    tipo_p = st.selectbox("Tipo de Prova", ["Masculino/Misto", "Feminino"])
    formato = st.selectbox("Formato", ["Todos contra Todos", "Eliminatória Direta"])
    
    if st.button("Definir Torneio e Gerar Jogos"):
        # Lógica de filtro: Misto entra na masculina
        if tipo_p == "Masculino/Misto":
            query = supabase.table("equipas").select("*").in_("ano", anos_selecionados).neq("genero", "Feminino").execute()
        else:
            query = supabase.table("equipas").select("*").in_("ano", anos_selecionados).eq("genero", "Feminino").execute()
        
        equipas_filtradas = [e['nome_equipa'] for e in query.data]
        
        if len(equipas_filtradas) < 2:
            st.error("Equipas insuficientes para criar o torneio.")
        else:
            st.write(f"Equipas encontradas: {', '.join(equipas_filtradas)}")
            # Aqui o sistema criaria os jogos na tabela 'jogos'
            st.info(f"Sugestão de formato: {formato}")

# --- CALENDÁRIO ---
elif menu == "Calendário Público":
    st.title("📅 Jogos e Resultados")
    jogos = supabase.table("jogos").select("*").execute()
    if jogos.data:
        st.table(jogos.data)
    else:
        st.write("Ainda não há jogos agendados.")