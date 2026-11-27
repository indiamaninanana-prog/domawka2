import urllib.request
import re
import sqlite3


class BBCParser:
    def __init__(self, url):
        self.url = url

    def get_top_10_films(self):
        req = urllib.request.Request(
            self.url,
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        html = urllib.request.urlopen(req).read().decode('utf-8')
        raw_titles = re.findall(r'<h[23][^>]*>(.*?)</h[23]>', html)

        films = []
        for title in raw_titles:
            clean_title = re.sub(r'<[^>]+>', '', title).strip()
            if clean_title and len(films) < 10:
                films.append(clean_title)

        return films


class DatabaseManager:
    def __init__(self, db_name="movies.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS top_movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT
            )
        ''')
        self.conn.commit()

    def save_movies(self, movies_list):
        self.cursor.execute('DELETE FROM top_movies')
        for movie in movies_list:
            self.cursor.execute('INSERT INTO top_movies (title) VALUES (?)', (movie,))
        self.conn.commit()

    def show_movies(self):
        self.cursor.execute('SELECT * FROM top_movies')
        rows = self.cursor.fetchall()
        for row in rows:
            print(f"{row[0]}. {row[1]}")

    def close(self):
        self.conn.close()


if __name__ == "__main__":
    url = "https://www.bbc.com/ukrainian/features-66330880"

    parser = BBCParser(url)
    movies = parser.get_top_10_films()

    db = DatabaseManager()
    db.save_movies(movies)
    db.show_movies()
    db.close()