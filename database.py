import sqlite3         # This loads the SQLite library so Python can work with .db files

def create_table():
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS movies ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "title TEXT NOT NULL,"
        "year INTEGER,"
        "rating REAL"
        ")"
    )
    conn.commit()
    conn.close()

def add_movie(title, year, rating):
      conn = sqlite3.connect("movies.db")
      cursor = conn.cursor()
      cursor.execute(
          "INSERT INTO movies (title, year, rating) VALUES (?, ?, ?)",
        (title, year, rating)
       )
      conn.commit()
      conn.close()

def view_movies():
    conn = sqlite3.connect("movies.db")   # open the database
    cursor = conn.cursor()                # create cursor to run SQL

    cursor.execute("SELECT * FROM movies")   # get all rows from the movies table
    rows = cursor.fetchall()                 # fetch all rows as a list

    conn.close()                              # close the database

    return rows                                # return the list of movies

def reset_movies():
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM movies")
    conn.commit()
    conn.close()













    
