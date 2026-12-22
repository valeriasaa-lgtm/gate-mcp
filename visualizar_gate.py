import streamlit as st
import sqlite3
import pandas as pd

st.title("Serena Gate - Registro de Auditoria")

try:
    conn = sqlite3.connect("gate.db")
    df = pd.read_sql_query("SELECT * FROM audit ORDER BY ts DESC", conn)
    conn.close()

    if len(df) > 0:
        col1, col2, col3 = st.columns(3)
        col1.metric("Total", len(df))
        col2.metric("Bloqueados", len(df[df.status == "BLOQUEADO"]))
        col3.metric("Concedidos", len(df[df.status == "CONCEDIDO"]))

        filtro = st.multiselect("Filtrar por estado", df.status.unique())
        if filtro:
            df = df[df.status.isin(filtro)]

        st. dataframe(df, use_container_width=True)
    else:
        st.info("Sin registros todavia")
except Exception as e:
    st.error(f"No se encontro gate.db: {e}")
