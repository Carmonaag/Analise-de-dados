import plotly.express as px
import streamlit as st

from analytics import filter_books, load_datasets

st.set_page_config(page_title="Análise de Livros", page_icon="📚", layout="wide")
st.title("📚 Análise Exploratória — Top 100 Trending Books")

df_top100_books, _ = load_datasets()

price_min = float(df_top100_books["book price"].min())
price_max = float(df_top100_books["book price"].max())
all_genres = sorted(df_top100_books["genre"].dropna().unique().tolist())

max_price = st.sidebar.slider("Preço máximo (US$)", price_min, price_max, price_max)
selected_genres = st.sidebar.multiselect("Gêneros", options=all_genres, default=all_genres)

df_books = filter_books(df_top100_books, max_price=max_price, genres=selected_genres)

col_k1, col_k2, col_k3 = st.columns(3)
col_k1.metric("Livros filtrados", len(df_books))
avg_price = f"${df_books['book price'].mean():.2f}" if not df_books.empty else "$0.00"
avg_rating = f"{df_books['rating'].mean():.2f}" if not df_books.empty else "0.00"
col_k2.metric("Preço médio", avg_price)
col_k3.metric("Nota média", avg_rating)

st.dataframe(df_books, use_container_width=True)

if not df_books.empty:
    year_counts = (
        df_books["year of publication"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    year_counts.columns = ["Ano de publicação", "Quantidade"]
    fig_years = px.bar(
        year_counts,
        x="Ano de publicação",
        y="Quantidade",
        title="Livros por ano de publicação",
    )
    fig_prices = px.histogram(
        df_books,
        x="book price",
        nbins=20,
        title="Distribuição de preços (US$)",
        labels={"book price": "Preço (US$)"},
    )
    col1, col2 = st.columns(2)
    col1.plotly_chart(fig_years, use_container_width=True)
    col2.plotly_chart(fig_prices, use_container_width=True)
else:
    st.info("Nenhum livro encontrado para os filtros selecionados.")
