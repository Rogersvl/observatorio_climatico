import streamlit as st
from connect_database import query_database
from dashboard import indicadores, climograma, tabela_diaria, precipitacao_semanal

def main():
    st.title("Observatório Climático Local")
    st.caption("Monitoramento e análise de dados meteorológico de cuiabá - MT")
    
    indicadores()

    st.divider()
    
    climograma()
    precipitacao_semanal()
    tabela_diaria()

if __name__ == "__main__":
    main()
    
