import streamlit as st

from analytics import get_book_reviews, get_book_summary, load_datasets

st.set_page_config(page_title="Reviews dos Livros", page_icon="💬", layout="wide")

df_top100_books, df_reviews = load_datasets()

books = sorted(df_top100_books["book title"].dropna().unique().tolist())
selected_book = st.sidebar.selectbox("Livro", books)

summary = get_book_summary(df_top100_books, selected_book)
reviews_df = get_book_reviews(df_reviews, selected_book)

st.title(summary["title"])
st.subheader(f"{summary['genre']} · {summary['author']}")

col1, col2, col3 = st.columns(3)
col1.metric("Preço", f"${summary['price']:.2f}")
col2.metric("Avaliação", f"{summary['rating']:.1f}")
col3.metric("Ano", summary["year"])

st.divider()

if reviews_df.empty:
    st.info("Nenhuma avaliação registrada para este livro no dataset.")
else:
    for _, row in reviews_df.iterrows():
        reviewer = row.get("reviewer", "Anônimo")
        rating = row.get("reviewer rating", "-")
        verified = "✅ Compra verificada" if str(row.get("is_verified", "")).upper() == "TRUE" else ""
        with st.chat_message("user"):
            st.markdown(f"**{row.get('review title', '')}** — Nota: {rating} {verified}")
            st.caption(f"Por {reviewer} · {row.get('date', '')}")
            st.write(row.get("review description", ""))
