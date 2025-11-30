import pandas as pd
import streamlit as st
import plotly.express as px


st.set_page_config(page_title="Dashboard Escolas", layout='wide')

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

st.title("Dashboard de Controle de Escolas")

uploaded = st.file_uploader("Envie um arquivo csv ", type =["csv"])

if uploaded:
    df = load_data(uploaded)

else:
    st.warning(" Nenhum arquivo enviado. Usando o CSV padrão carregado aqui no chat.")
    df = pd.read_csv("/mnt/data/arquivo_tratado.csv")


st.sidebar.header("Filtros")

situacao_escola = st.sidebar.multiselect(
    "situação escola",
    df["situacao_escola"].unique(),
    default= df["situacao_escola"].unique()
)
    
situacao_pagamento = st.sidebar.multiselect(

    "situação pagamento",
    df["situacao_pagamento"].unique(),
    default= df["situacao_pagamento"].unique()
)


situacao_servico = st.sidebar.multiselect(

    "situação serviço",
    df["situacao_servico"].unique(),
    default= df["situacao_servico"].unique()
)

df_filt = df[
    (df["situacao_escola"].isin(situacao_escola)) &
    (df["situacao_pagamento"].isin(situacao_pagamento)) &
    (df["situacao_servico"].isin(situacao_servico)) 
]

col1, col2, col3, col4 =st.columns(4)

col1.metric("total de escolas", len(df_filt))
col2.metric("pagamentos pendentes", len(df_filt))
col3.metric("serviço baixo", sum(df_filt["situacao_servico"] == "baixo"))
col4.metric("serviço muito baixo", sum(df_filt["situacao_servico"] == "muito baixo"))

st.subheader("Dados filtrados")
st.dataframe(df_filt , use_container_width= True)


col_g1, col_g2 = st.columns(2)

# 🔹 Gráfico 1: Pagamentos
df_pag = df_filt["situacao_pagamento"].value_counts().reset_index()
df_pag.columns = ["categoria", "quantidade"]  

df_pag["categoria"] = df_pag["categoria"].astype(str)
df_pag["quantidade"] = df_pag["quantidade"].astype(int)

fig1 = px.bar(
    df_pag,
    x="categoria",
    y="quantidade",
    title="Status do Pagamento"
)

with col_g1:
    st.plotly_chart(fig1, use_container_width=True)

# 🔹 Gráfico 2: Situação do Serviço
fig2 = px.pie(
    df_filt,
    names="situacao_servico",
    title="Situação do Serviço"
)

with col_g2:
    st.plotly_chart(fig2, use_container_width=True)



st.download_button(
    "📥 Baixar CSV Filtrado",
    df_filt.to_csv(index=False),
    file_name="dados_filtrados.csv",
    mime="text/csv"
)