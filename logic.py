import json
import os


def load_movies(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []


def save_movies(path: str, movies: list[dict]) -> None:
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=2)


def add_movie(movies: list[dict], title: str, year: int) -> list[dict]:
    new_id = max([m['id'] for m in movies], default=0) + 1
    new_movie = {'id': new_id, 'title': title, 'year': year, 'watched': False}
    return movies + [new_movie]


def mark_watched(movies: list[dict], movie_id: int) -> list[dict]:
    for movie in movies:
        if movie['id'] == movie_id:
            movie['watched'] = True
    return movies


def find_by_year(movies: list[dict], year: int) -> list[dict]:
    return [m for m in movies if m['year'] == year]
