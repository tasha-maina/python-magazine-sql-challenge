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
        return f"Article(title='{self._title}')"

    def __eq__(self, other):
        if not isinstance(other, Article):
            return False
        if self.id is not None and other.id is not None:
            return self.id == other.id
        return (
            self.title == other.title
            and getattr(self.author, "id", None) == getattr(other.author, "id", None)
            and getattr(self.magazine, "id", None) == getattr(other.magazine, "id", None)
        )

    def __repr__(self):
        author_name = getattr(self.author, "name", None)
        return f"<Article title='{self._title}' author={author_name}>"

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
