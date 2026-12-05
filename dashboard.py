import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from connect_database import query_database
from datetime import timedelta


def indicadores():
    st.markdown("## Indicadores Climáticos")
    st.write("Aqui estão alguns indicadores climáticos importantes:")
    
    df_max_temp = query_database("SELECT MAX(temperatura_maxima) as max_temp FROM clima_diario")
    if df_max_temp.empty or df_max_temp['max_temp'].isnull().all():
        st.warning("Não há dados de temperatura disponíveis para o período selecionado.")
        return

    max_temp = df_max_temp['max_temp'][0]
    st.metric(label="Temperatura Máxima Registrada no período (°C)", value=f"{max_temp:.2f}")

    if df_max_temp.empty or df_max_temp['max_temp'].isnull().all():
        st.warning("Não há dados de temperatura disponíveis para o período selecionado.")
        return
    
    
    df = query_database("SELECT AVG((temperatura_minima + temperatura_maxima) / 2) as temperatura_media FROM clima_diario")
    avg_temp = df['temperatura_media'][0]
    st.metric(label="Temperatura Média Estimada (°C)", value=f"{avg_temp:.2f}")
     
    df_precip = query_database("SELECT SUM(precipitacao) as total_precip FROM clima_diario")
    total_precip = df_precip['total_precip'][0]
    st.metric(label="Precipitação Total (mm)", value=f"{total_precip:.2f}")
        

def climograma():
    st.subheader("Comportamento Meteorológico")
    st.caption("Variação diária das temperaturas mínima e máxima e da precipitação em Cuiabá - MT")

    data_climo = query_database("SELECT data, temperatura_minima, temperatura_maxima, precipitacao FROM clima_diario ORDER BY data ASC")

    if data_climo.empty:
        st.warning("Nenhum dado disponível para o período selecionado.")
        return
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(
            x=data_climo['data'],
            y=data_climo['precipitacao'],
            name="Precipitação (mm)",
            marker_color="rgba(54,162,235,0.6)",
        ),
        secondary_y=False,
    )


    fig.add_trace(
        go.Scatter(
            x=data_climo['data'],
            y=data_climo['temperatura_maxima'],
            name="Temperatura Máxima (°C)",
            mode="lines+markers",
            line=dict(color="#e63946", width=2),

        ),
        secondary_y=True,
    )

    fig.add_trace(
        go.Scatter(
            x=data_climo['data'],
            y=data_climo['temperatura_minima'],
            name="Temperatura Mínima (°C)",
            mode="lines+markers",
            line=dict(color="#1d3557", width=2),
        ),
        secondary_y=True,
    )

    fig.update_layout(

        hovermode="x unified",
        legend=dict(orientation="h", y=1.12),
        margin=dict(l=20, r=20, t=60, b=20),
    )

    fig.update_yaxes(title_text="Precipitação (mm)", secondary_y=False, rangemode="tozero")
    fig.update_yaxes(title_text="Temperatura (°C)", secondary_y=True)
    fig.update_xaxes(title_text="Data")
    st.plotly_chart(fig, width='stretch')


def tabela_diaria():
    st.markdown("## Tabela de dados diários")
    df_data = query_database("SELECT data, temperatura_minima, temperatura_maxima, precipitacao from clima_diario ORDER BY data DESC")

    if df_data.empty:
        st.warning("Não há dados meterológicos disponíveis para o período selecionado.")
        return

    event = st.dataframe(df_data, width='stretch', hide_index=True, on_select='rerun', selection_mode='single-row')
    if event.selection.rows:
        indice = event.selection.rows[0]
        dia_selecionado = df_data.iloc[indice]
        # st.write(f"Data selecionada: {type(dia_selecionado['data'])}")
    
        data_anterior = dia_selecionado['data'] - timedelta(days=1)
        if data_anterior < df_data['data'].min():
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(label="Temperatura Máxima (°C)", value=f"{dia_selecionado['temperatura_maxima']:.2f}",
                delta="N/A"
                )
            with col2:
                st.metric(label="Temperatura Mínima (°C)", value=f"{dia_selecionado['temperatura_minima']:.2f}",
                delta="N/A"
                )
            with col3:
                st.metric(label="Precipitação (mm)", value=f"{dia_selecionado['precipitacao']:.2f}",
                delta="N/A", delta_color="off")

            st.warning("Não há dados disponíveis para o dia anterior.")
            return
            
        df_anterior = query_database("""
            SELECT 
                data, 
                temperatura_minima, 
                temperatura_maxima, 
                precipitacao 
            from clima_diario 
            WHERE data = ? 
            """, [data_anterior])
        
        if df_anterior.empty:
            st.warning("Não há dados disponíveis para o dia anterior.")
            return
        
        diferenca_max = (dia_selecionado['temperatura_maxima'] - df_anterior['temperatura_maxima'].iloc[0])
        diferenca_min = (dia_selecionado['temperatura_minima'] - df_anterior['temperatura_minima'].iloc[0])
        diferenca_precip = (dia_selecionado['precipitacao'] - df_anterior['precipitacao'].iloc[0])

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(label="Temperatura Máxima (°C)", value=f"{dia_selecionado['temperatura_maxima']:.2f}",
            delta=f"{diferenca_max:+.2f} °C"
            
            )
        
        with col2:
            st.metric(label="Temperatura Mínima (°C)", value=f"{dia_selecionado['temperatura_minima']:.2f}",
            delta=f"{diferenca_min:+.2f} °C"
            )

        with col3:
            st.metric(label="Precipitação (mm)", value=f"{dia_selecionado['precipitacao']:.2f}",
            delta=f"{diferenca_precip:+.2f} mm", delta_color="off")
            

        # st.metric(label="temperatura maxima do dia anterior (°C)", value=f"{diferenca:+.2f} °C")

        

def precipitacao_semanal():

    st.subheader("Precipitação acumulada a cada 7 dias")
    data = query_database("""
        SELECT 
            MIN(data) as inicio,
            MAX(data) as fim,
            SUM(precipitacao) as precipitacao_acumulada
        FROM clima_diario
        GROUP BY FLOOR((data - DATE '2026-10-01') / 7)
        ORDER BY inicio
    """)
    if data.empty:
        st.warning("Não há dados de precipitação disponíveis para a semana.")
        return
    
    data["periodo"] = (
    data["inicio"].dt.strftime("%d/%m")
    + " - "
    + data["fim"].dt.strftime("%d/%m")
)
    print(data)

    fig = px.bar(
        data,
        x="periodo",
        y="precipitacao_acumulada",
        text="precipitacao_acumulada",
        labels={
            "periodo": "Período",
            "precipitacao_acumulada": "Precipitação acumulada (mm)"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.1f} mm",
        textposition="outside"
    )

    st.plotly_chart(fig, width='stretch')

