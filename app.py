import streamlit as st
import pandas as pd
from api_client import obtener_clima
from database import inicializar_db, guardar_consulta, obtener_historial

inicializar_db()

st.sidebar.title("Navegación")
opcion = st.sidebar.selectbox("Ir a:", ["Consultar Clima", "Consultas Realizadas"])

ciudades = {
    "San Pedro Sula": {"lat": 15.5042, "lon": -88.0250},
    "Tegucigalpa": {"lat": 14.0818, "lon": -87.2068},
    "Ciudad de México": {"lat": 19.4326, "lon": -99.1332},
    "Madrid": {"lat": 40.4168, "lon": -3.7038},
    "Miami": {"lat": 25.7617, "lon": -80.1918}
}

if opcion == "Consultar Clima":
    st.title("Monitoreo Climatológico")
    ciudad_sel = st.selectbox("Selecciona una ciudad:", list(ciudades.keys()))

    if st.button("Consultar Clima"):
        coordenadas = ciudades[ciudad_sel]
        clima = obtener_clima(coordenadas["lat"], coordenadas["lon"])
        
        if clima:
            temp = clima.get("temperature_2m")
            viento = clima.get("wind_speed_10m")
            humedad = clima.get("relative_humidity_2m")
            hora_local = clima.get("time").replace("T", " ")
            
            guardar_consulta(ciudad_sel, temp)
            
            st.subheader(f"Clima en {ciudad_sel}")
            st.caption(f"Hora local: {hora_local}")
            
            col1, col2, col3 = st.columns(3)
            col1.metric(label="Temperatura", value=f"{temp} °C")
            col2.metric(label="Humedad", value=f"{humedad} %")
            col3.metric(label="Viento", value=f"{viento} km/h")
        else:
            st.error("No se pudieron obtener los datos del clima.")

elif opcion == "Consultas Realizadas":
    st.title("Historial de Consultas")
    historial = obtener_historial()

    if historial:
        df = pd.DataFrame(historial, columns=["Ciudad", "Temperatura (°C)", "Fecha/Hora Registro"])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Aún no hay consultas registradas en la base de datos.")