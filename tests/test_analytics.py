import pytest

from analytics import filter_books, get_book_reviews, get_book_summary, load_datasets


def test_load_datasets_and_columns():
    df_books, df_reviews = load_datasets()
    assert not df_books.empty
    assert not df_reviews.empty
    assert {"book title", "book price", "rating", "genre"}.issubset(df_books.columns)
    assert {"book name", "reviewer", "reviewer rating", "review description"}.issubset(df_reviews.columns)


def test_filter_books_by_price_and_genre():
    df_books, _ = load_datasets()
    filtered = filter_books(df_books, max_price=15.0, genres=["Memoir"])
    assert not filtered.empty
    assert (filtered["book price"] <= 15.0).all()
    assert (filtered["genre"] == "Memoir").all()


def test_get_book_summary_and_reviews():
    df_books, df_reviews = load_datasets()
    summary = get_book_summary(df_books, "The Woman in Me")
    assert summary["title"] == "The Woman in Me"
    assert summary["price"] > 0

    reviews = get_book_reviews(df_reviews, "The Woman in Me")
    assert not reviews.empty
    assert "reviewer rating" in reviews.columns


def test_get_book_summary_missing_raises():
    df_books, _ = load_datasets()
    with pytest.raises(ValueError):
        get_book_summary(df_books, "Livro Inexistente XYZ")
