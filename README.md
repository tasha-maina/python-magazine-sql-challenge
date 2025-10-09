# 📰 Magazine SQL Challenge

A Python project that models a simple magazine publishing system using **SQLite3** as the database.  
It demonstrates one-to-many relationships between **Authors**, **Magazines**, and **Articles**.

---

## 🚀 Features
- Uses **SQLite** for data storage and relationships.
- Includes models for:
  - **Author** – can write many articles.
  - **Magazine** – can publish many articles.
  - **Article** – belongs to one author and one magazine.
- Supports saving and retrieving data dynamically.
- Unit tests created with **pytest**.

## 🧠 How It Works
The project connects to a local SQLite database called `magazine.db` using Python’s built-in `sqlite3` module.

- The `database_utils.py` file manages:
  - Database connection
  - Table creation (`authors`, `magazines`, and `articles`)
- Each model (`Author`, `Magazine`, `Article`) handles saving and retrieving data through SQL queries.

When you run `debug.py`, it:
1. Creates the tables.
2. Adds authors, magazines, and articles.
3. Prints out relationships (who wrote what, which magazine published which articles, and top publishers).

## 🧩 File Structure
python-magazine-sql-challenge/
│
├── lib/
│ ├── init.py
│ ├── article.py
│ ├── author.py
│ ├── magazine.py
│ └── database_utils.py
│
├── debug.py # Demo script showing how everything works
├── fix_db.py # Utility file to recreate or reset the database
├── test_debug.py # Unit tests using pytest
├── magazine.db # SQLite database file
├── requirements.txt # Dependencies
└── README.md # Project overview

## 🧪 Running the Project

### 1️⃣ Install dependencies
Make sure you’re in your virtual environment, then run:
pip install -r requirements.txt
2️⃣ Run the demo script

This creates tables and populates sample data:

python debug.py

3️⃣ Run the tests

To verify everything works:

pytest -x

🧱 Database Structure
Table	Columns
authors	id, name
magazines	id, name, category
articles	id, title, author_id, magazine_id

Foreign keys connect:

articles.author_id → authors.id

articles.magazine_id → magazines.id

📘 Example Output

When running python debug.py:

Authors and their articles:
Natasha: ['How to pull the perfect shot', 'Milk steaming 101']
Alice: ['Cold brew basics']

Magazines and their articles:
Daily Brew (Hot Coffees): ['How to pull the perfect shot', 'Milk steaming 101']
Iced Press (Iced Coffees): ['Cold brew basics']

Top publisher: Daily Brew (Hot Coffees)

🧑‍💻 Author

Natasha Maina
Project developed as part of a Python–SQLite challenge.

🪄 License

This project is open source and available under the MIT License