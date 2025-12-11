from logic import load_movies, save_movies, add_movie, mark_watched, find_by_year

DATA_FILE = 'movies.json'


def print_movies(movies):
    for m in movies:
        status = '✓' if m['watched'] else ' '
        print(f"{m['id']}. {m['title']} ({m['year']}) {status}")


movies = load_movies(DATA_FILE)

while True:
    print("\n1. Показать все фильмы")
    print("2. Добавить фильм")
    print("3. Отметить как просмотренный")
    print("4. Найти по году")
    print("0. Выход")

    choice = input("Выберите: ").strip()

    if choice == '1':
        print_movies(movies)
    elif choice == '2':
        title = input("Название: ").strip()
        if not title:
            print("Введите название фильма")
        year = int(input("Год: "))
        if year < 1900:
            print("Нельзя добавить фильм с годом меньше 1900.")
        else:
            if year > 2025:
                print("Такого фильма нету")
        movies = add_movie(movies, title, year)
        save_movies(DATA_FILE, movies)
    elif choice == '3':
        movie_id = int(input("ID фильма: "))
        movies = mark_watched(movies, movie_id)
        save_movies(DATA_FILE, movies)
    elif choice == '4':
        year = int(input("Год: "))
        found = find_by_year(movies, year)
        print_movies(found)
    elif choice == '0':
        break

