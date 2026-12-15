"""Funções puras de carga, filtragem e consulta dos datasets de livros e reviews."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

import pandas as pd

DEFAULT_BASE_DIR = Path(__file__).resolve().parent


def load_datasets(base_dir: str | Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Carrega os datasets de livros e avaliações de clientes."""
    root = Path(base_dir) if base_dir is not None else DEFAULT_BASE_DIR
    books_path = root / "datasets" / "Top-100 Trending Books.csv"
    reviews_path = root / "datasets" / "customer reviews.csv"
    df_books = pd.read_csv(books_path)
    df_reviews = pd.read_csv(reviews_path)
    return df_books, df_reviews


def filter_books(
    df_books: pd.DataFrame,
    max_price: float,
    genres: Optional[Iterable[str]] = None,
) -> pd.DataFrame:
    """Filtra livros por preço máximo e opcionalmente por gêneros."""
    filtered = df_books[df_books["book price"] <= max_price]
    if genres is not None:
        genre_list = list(genres)
        filtered = filtered[filtered["genre"].isin(genre_list)]
    return filtered.copy()


def get_book_summary(df_books: pd.DataFrame, book_title: str) -> dict[str, object]:
    """Retorna metadados principais de um livro específico."""
    matches = df_books[df_books["book title"] == book_title]
    if matches.empty:
        raise ValueError(f"Livro não encontrado: {book_title!r}")
    row = matches.iloc[0]
    return {
        "title": str(row["book title"]),
        "author": str(row["author"]),
        "genre": str(row["genre"]),
        "price": float(row["book price"]),
        "rating": float(row["rating"]),
        "year": int(row["year of publication"]),
    }


def get_book_reviews(df_reviews: pd.DataFrame, book_title: str) -> pd.DataFrame:
    """Retorna as avaliações de um livro com colunas explícitas."""
    cols = [
        "review title",
        "reviewer",
        "reviewer rating",
        "review description",
        "is_verified",
        "date",
    ]
    subset = df_reviews[df_reviews["book name"] == book_title]
    available = [c for c in cols if c in subset.columns]
    return subset[available].copy()
