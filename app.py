import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv')   # atenção: agora o app está na raiz, junto do CSV

st.header('Dashboard de Vendas de Carros')   # um título para o seu painel

hist_button = st.button('Criar histograma')
if hist_button:
    st.write('Criando um histograma da quilometragem')
    fig = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.button('Criar gráfico de dispersão')
if scatter_button:
    st.write('Criando um gráfico de dispersão: quilometragem x preço')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)