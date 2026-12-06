import sqlite3

conn = sqlite3.connect("online_store_lab11.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS tauar (
    id INTEGER PRIMARY KEY,
    atauy TEXT,
    bagasy REAL
)
""")

cursor.execute("SELECT COUNT(*) FROM tauar")
if cursor.fetchone()[0] == 0:
    cursor.executemany(
        "INSERT INTO tauar (atauy, bagasy) VALUES (?, ?)",
        [
            ("Laptop", 360000),
            ("Smartphone", 180000),
            ("Headphones", 15000),
            ("Mouse", 5000),
            ("Keyboard", 12000)
        ]
    )


conn.commit()

print("Derekqor satti quryldy!")

conn.close() 