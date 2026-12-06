import sqlite3

conn = sqlite3.connect("online_store_lab11.db")
cursor = conn.cursor()

atauy = input("Tauar atauyn engiziniz: ")

# Қорғалмаған SQL сұранысы
query = f"SELECT * FROM tauar WHERE atauy = '{atauy}'"

print("SQL suranysy:", query)

cursor.execute(query)
tauarlar = cursor.fetchall()

if tauarlar:
    for tauar in tauarlar:
        print(tauar)
else:
    print("Tauar tabylmady!")

conn.close()