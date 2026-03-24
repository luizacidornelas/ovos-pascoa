import streamlit as st
import pandas as pd

st.title("Lista de Ovos por Mãe 💛")

url = "https://docs.google.com/spreadsheets/d/1MlQyHkV9kBlpimKn6MPWol4ZXT5aNKQwRvmoKcXbiVk/export?format=csv&gid=0"

mapa_maes = {
    "Alrineide": "neide",
    "Ana Beatriz": "Beatriz",
    "Ana Paula": "Ana",
    "Claudia": "Claudia",
    "Claudiana": "Claudiana",
    "Elisvalda": "Liz",
    "Débora": "Bispa Debora",
    "Ivone": "Morena",
    "Karoline": "Karol",
    "Letícia": "Letícia",
    "Lucivania": "Lucivania",
    "Maria Verônica": "Verônica",
}

if st.button("Atualizar lista 💛"):

    df = pd.read_csv(url)
    df = df.dropna(how="all").copy()
    df.columns = [str(col).strip() for col in df.columns]

    df = df[
        df["MÃE RESPONSÁVEL"].notna() &
        df["PRODUTO"].notna()
    ].copy()

    for col in ["NOME", "DATA DE ENTREGA", "PRODUTO", "MÃE RESPONSÁVEL", "STATUS DE ENTREGA"]:
        df[col] = df[col].astype(str).str.strip()

    df["QUANTIDADE"] = pd.to_numeric(df["QUANTIDADE"], errors="coerce").fillna(1).astype(int)

    linhas = []

    for _, row in df.iterrows():
        mae = row["MÃE RESPONSÁVEL"]
        produto = row["PRODUTO"]
        quantidade = row["QUANTIDADE"]
        data = row["DATA DE ENTREGA"]
        cliente = row["NOME"]
        status = row["STATUS DE ENTREGA"].lower()

        texto = f"- {quantidade} de {produto} | {data} ({cliente})"

        if "pendente" in status:
            texto = f"*{texto}*"

        linhas.append({
            "MÃE RESPONSÁVEL": mae,
            "ITEM": texto
        })

    df_exp = pd.DataFrame(linhas)

    # 🔥 TEXTO FINAL (formato WhatsApp)
    texto_final = ""

    for i, (mae, grupo) in enumerate(df_exp.groupby("MÃE RESPONSÁVEL", sort=False), start=1):
        nome_zap = mapa_maes.get(mae, mae)

        texto_final += f"*{i}. {mae}* @{nome_zap}\n"

        for item in grupo["ITEM"]:
            texto_final += item + "\n"

        texto_final += "\n"

    # 👉 MOSTRA SEM FORMATAR (IMPORTANTE)
    st.text(texto_final)
