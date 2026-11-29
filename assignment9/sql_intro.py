import sqlite3

try:
    with sqlite3.connect("../db/magazines.db") as conn:
        print("Database created and connected successfully.")

    conn.close()

except sqlite3.Error as e:
    print(e)