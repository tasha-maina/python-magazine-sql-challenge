from lib.database_utils import create_tables
from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

def setup_and_demo():
    create_tables()

    # Add authors
    a1 = Author("Natasha")
    a1.save()
    a2 = Author("Alice")
    a2.save()

    # Add magazines
    m1 = Magazine("Daily Brew", "Hot Coffees")
    m1.save()
    m2 = Magazine("Iced Press", "Iced Coffees")
    m2.save()

    # Add articles
    art1 = Article("How to pull the perfect shot", content="...", author=a1, magazine=m1)
    art1.save()
    art2 = Article("Cold brew basics", content="...", author=a2, magazine=m2)
    art2.save()
    art3 = Article("Milk steaming 101", content="...", author=a1, magazine=m1)
    art3.save()

    # Display data nicely
    print("Authors and their articles:")
    for a in [a1, a2]:
        print(f"{a.name}: {[article.title for article in a.articles()]}")

    print("\nMagazines and their articles:")
    for m in [m1, m2]:
        print(f"{m.name} ({m.category}): {m.article_titles()}")

    print("\nTop publisher:", Magazine.top_publisher())

if __name__ == "__main__":
    setup_and_demo()
