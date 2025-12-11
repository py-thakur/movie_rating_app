from database import create_table, add_movie, view_movies, reset_movies

print("Movie Rate App")

create_table()       # make sure table exists
reset_movies()       # clear old movies

# Add 5 new movies
add_movie("Interstellar", 2014, 8.6)
add_movie("Inception", 2010, 8.8)
add_movie("Titanic", 1997, 7.8)
add_movie("The Dark Knight", 2008, 9.0)
add_movie("Avengers: Endgame", 2019, 8.4)

# View and print movies nicely
movies = view_movies()

for movie in movies:
    movie_id, title, year, rating = movie
    print(f"{movie_id}. {title} ({year}) - Rating: {rating}")




