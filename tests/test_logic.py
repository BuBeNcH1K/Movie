import pytest
from logic import load_movies, add_movie, mark_watched, find_by_year


def test_load_movies_no_file():
    assert load_movies('nonexistent.json') == []


def test_add_movie():
    movies = [{'id': 1, 'title': 'Test', 'year': 2000, 'watched': False}]
    new_movies = add_movie(movies, 'New', 2001)
    assert len(new_movies) == 2
    assert new_movies[1]['title'] == 'New'


def test_mark_watched():
    movies = [{'id': 1, 'title': 'Test', 'year': 2000, 'watched': False}]
    updated = mark_watched(movies, 1)
    assert updated[0]['watched'] == True


def test_find_by_year():
    movies = [{'id': 1, 'title': 'Test', 'year': 2000, 'watched': False}]
    found = find_by_year(movies, 2000)
    assert len(found) == 1
