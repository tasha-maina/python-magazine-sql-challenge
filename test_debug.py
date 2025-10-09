from lib.database_utils import create_tables
from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

def test_author_article_relationship():
    create_tables()
    a = Author("Test Author")
    a.save()

    m = Magazine("Coffee Monthly", "Brewing")
    m.save()

    art = Article("Perfect Espresso", content="Brew it right", author=a, magazine=m)
    art.save()

    assert art in a.articles()


def test_magazine_top_publisher():
    create_tables()
    a1 = Author("Alice")
    a1.save()
    m1 = Magazine("Top Mag", "Lifestyle")
    m1.save()

    Article("A1", content="x", author=a1, magazine=m1).save()
    Article("A2", content="x", author=a1, magazine=m1).save()

    assert Magazine.top_publisher().name == "Top Mag"
