import streamlit as st
import pandas as pd

st.title("Анализ данных")

file = st.file_uploader(
    "Загрузите CSV или XLSX",
    type=["csv", "xlsx"]
)

if st.button("Обработать"):

    if file is not None:

        if file.name.endswith(".csv"):
            df = pd.read_csv(file)

        elif file.name.endswith(".xlsx"):
            df = pd.read_excel(file)

        st.subheader("Данные")
        st.dataframe(df)

    else:
        st.warning("Загрузите файл")