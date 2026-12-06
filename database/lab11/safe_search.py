import sqlite3

conn = sqlite3.connect("online_store_lab11.db")
cursor = conn.cursor()

atauy = input("Тауар атауын енгізіңіз: ")

# Қауіпсіз SQL сұранысы
query = "SELECT * FROM tauar WHERE atauy = ?"

# Параметр арқылы деректерді беру
cursor.execute(query, (atauy,))

tauarlar = cursor.fetchall()

if tauarlar:
    for tauar in tauarlar:
        print(tauar)
else:
    print("Тауар табылмады!")

conn.close()