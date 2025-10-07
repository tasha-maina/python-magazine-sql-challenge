import sqlite3

conn = sqlite3.connect("magazine.db")
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE articles ADD COLUMN content TEXT;")
    print("✅ Added 'content' column successfully.")
except sqlite3.OperationalError as e:
    print("⚠️ Skipped:", e)

conn.commit()
conn.close()
