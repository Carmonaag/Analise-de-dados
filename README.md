# Análise de Dados — Top 100 Trending Books

Dashboard interativo em **Streamlit**, **Pandas** e **Plotly** para explorar preços, notas, gêneros, anos de publicação e avaliações de clientes dos livros mais populares.

## 🚀 Funcionalidades
- Filtros combinados por **preço máximo** e **gêneros**
- KPIs dinâmicos (livros filtrados, preço médio e nota média)
- Gráficos interativos por ano de publicação e distribuição de preços
- Página dedicada para consulta de **avaliações por livro** (`pages/books_reviews.py`)

## ▶️ Como executar
```bash
git clone https://github.com/Carmonaag/Analise-de-dados.git
cd Analise-de-dados
pip install -r requirements.txt
streamlit run streamlit_app.py
# ou: python runner.py
```

## 🧪 Testes
```bash
pytest -q tests/
```
