from .database_utils import get_connection

class Magazine:
    def __init__(self, name, category, id=None):
        self._name = name
        self._category = category
        self.id = id

    @property
    def name(self):
        return self._name

    @property
    def category(self):
        return self._category

    def __str__(self):
        return f"{self._name} ({self._category})"

    def save(self):
        conn = get_connection()
        cursor = conn.cursor()

        if self.id:
            cursor.execute(
                "UPDATE magazines SET name=?, category=? WHERE id=?",
                (self.name, self.category, self.id)
            )
        else:
            cursor.execute(
                "INSERT INTO magazines (name, category) VALUES (?, ?)",
                (self.name, self.category)
            )
            self.id = cursor.lastrowid

        conn.commit()
        conn.close()

    def articles(self):
        """Return all articles in this magazine."""
        from .article import Article
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM articles WHERE magazine_id=?", (self.id,))
        rows = cursor.fetchall()
        conn.close()
        return [Article(row["title"], id=row["id"]) for row in rows]

    def contributors(self):
        """Return all unique authors who have written for this magazine."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT DISTINCT a.*
            FROM authors a
            JOIN articles ar ON a.id = ar.author_id
            WHERE ar.magazine_id = ?
        """, (self.id,))
        rows = cursor.fetchall()
        conn.close()
        from .author import Author
        return [Author(row["name"], id=row["id"]) for row in rows]

    def article_titles(self):
        """Return a list of titles for all articles in this magazine."""
        articles = self.articles()
        return [article.title for article in articles]

    @classmethod
    def top_publisher(cls):
        """Return the magazine that has published the most articles."""
        from .article import Article
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT magazine_id, COUNT(*) AS article_count
            FROM articles
            GROUP BY magazine_id
            ORDER BY article_count DESC
            LIMIT 1
        """)
        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        top_magazine_id = row["magazine_id"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM magazines WHERE id=?", (top_magazine_id,))
        mag_row = cursor.fetchone()
        conn.close()

        return cls(mag_row["name"], mag_row["category"], id=mag_row["id"])
