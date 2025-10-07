from .database_utils import get_connection

class Article:
    def __init__(self, title, content=None, author=None, magazine=None, id=None):
        self._title = title
        self._content = content
        self.author = author
        self.magazine = magazine
        self.id = id

    @property
    def title(self):
        return self._title

    @property
    def content(self):
        return self._content

    def __str__(self):
        return self._title

    def save(self):
        conn = get_connection()
        cursor = conn.cursor()

        author_id = self.author.id if self.author else None
        magazine_id = self.magazine.id if self.magazine else None

        if self.id:
            cursor.execute(
                "UPDATE articles SET title=?, content=?, author_id=?, magazine_id=? WHERE id=?",
                (self.title, self.content, author_id, magazine_id, self.id)
            )
        else:
            cursor.execute(
                "INSERT INTO articles (title, content, author_id, magazine_id) VALUES (?, ?, ?, ?)",
                (self.title, self.content, author_id, magazine_id)
            )
            self.id = cursor.lastrowid

        conn.commit()
        conn.close()
