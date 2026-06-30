import streamlit as st
import pandas as pd
from api_client import buscar_ciudad, obtener_clima, describir_clima

st.set_page_config(page_title="Clima - Christopher Martinez")

st.title("Consulta del Clima")

ciudades = [
    "Tegucigalpa", "San Pedro Sula", "La Ceiba", "Choloma", "El Progreso",
    "Choluteca", "Comayagua", "Puerto Cortes", "Danli", "Juticalpa"
]

st.sidebar.header("Buscar ciudad")
ciudad = st.sidebar.selectbox("Selecciona una ciudad", ciudades)
otra = st.sidebar.text_input("O escribe otra ciudad")

if otra:
    ciudad = otra

if st.sidebar.button("Consultar clima"):
    resultados = buscar_ciudad(ciudad)

    if not resultados:
        st.error("No se encontro la ciudad.")
    else:
        lugar = resultados[0]
        datos = obtener_clima(lugar["latitude"], lugar["longitude"])

        if not datos:
            st.error("No se pudo obtener el clima.")
        else:
            actual = datos["current"]
            unidades = datos["current_units"]

            st.header(f"{lugar['name']}, {lugar.get('country', '')}")
            st.subheader(describir_clima(actual["weather_code"]))

            col1, col2, col3 = st.columns(3)
            col1.metric("Temperatura", f"{actual['temperature_2m']} {unidades['temperature_2m']}")
            col2.metric("Humedad", f"{actual['relative_humidity_2m']} {unidades['relative_humidity_2m']}")
            col3.metric("Viento", f"{actual['wind_speed_10m']} {unidades['wind_speed_10m']}")

            st.subheader("Temperatura por hora (proximas 24 horas)")
            horas = datos["hourly"]
            df_horas = pd.DataFrame({
                "Hora": pd.to_datetime(horas["time"]),
                "Temperatura": horas["temperature_2m"],
            }).head(24).set_index("Hora")
            st.line_chart(df_horas)

            st.subheader("Pronostico de 7 dias")
            dias = datos["daily"]
            df_dias = pd.DataFrame({
                "Fecha": dias["time"],
                "Clima": [describir_clima(c) for c in dias["weather_code"]],
                "Minima": dias["temperature_2m_min"],
                "Maxima": dias["temperature_2m_max"],
                "Lluvia (mm)": dias["precipitation_sum"],
            })
            st.dataframe(df_dias)
else:
    st.info("Elige una ciudad en el menu lateral y presiona Consultar clima.")
