import sqlite3

def add_publisher(cursor, name):
    try:
        cursor.execute(
            "INSERT INTO publishers (name) VALUES (?)", (name,)
        )
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_magazine(cursor, name, publisher_name):
    try:
        cursor.execute(
            "SELECT publisher_id FROM publishers WHERE name = ?",
            (publisher_name,)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            publisher_id = results[0][0]

            cursor.execute(
                "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
                (name, publisher_id)
            )
        else:
            print("Publisher not found.")

    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_subscriber(cursor, name, address):
    try:
        cursor.execute(
            "SELECT * FROM subscribers WHERE name = ? AND address = ?",
            (name, address)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"{name} is already in the database.")
        else:
            cursor.execute(
                "INSERT INTO subscribers (name, address) VALUES (?, ?)",
                (name, address)
            )

    except sqlite3.Error as e:
        print(e)

def add_subscription(cursor, name, address, magazine_name, expiration_date):
    try:
        cursor.execute(
            "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
            (name, address)
        )
        subscribers = cursor.fetchall()

        cursor.execute(
            "SELECT magazine_id FROM magazines WHERE name = ?",
            (magazine_name,)
        )
        magazines = cursor.fetchall()

        if len(subscribers) > 0 and len(magazines) > 0:
            subscriber_id = subscribers[0][0]
            magazine_id = magazines[0][0]

            cursor.execute(
                "SELECT * FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?",
                (subscriber_id, magazine_id)
            )
            results = cursor.fetchall()

            if len(results) > 0:
                print(f"{name} already subscribes to {magazine_name}.")
            else:
                cursor.execute(
                    "INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?)",
                    (subscriber_id, magazine_id, expiration_date)
                )
        else:
            print("Subscriber or magazine not found.")

    except sqlite3.Error as e:
        print(e)

try:
    with sqlite3.connect("../db/magazines.db") as conn:
        conn.execute("PRAGMA foreign_keys = 1")

        conn.execute("""
            CREATE TABLE IF NOT EXISTS publishers (
                publisher_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS magazines (
                magazine_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                publisher_id INTEGER NOT NULL,
                FOREIGN KEY (publisher_id)
                    REFERENCES publishers(publisher_id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS subscribers (
                subscriber_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                address TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS subscriptions (
                subscription_id INTEGER PRIMARY KEY,
                subscriber_id INTEGER NOT NULL,
                magazine_id INTEGER NOT NULL,
                expiration_date TEXT NOT NULL,
                FOREIGN KEY (subscriber_id)
                    REFERENCES subscribers(subscriber_id),
                FOREIGN KEY (magazine_id)
                    REFERENCES magazines(magazine_id)
            )
        """)

        print("Tables created successfully.")
        cursor = conn.cursor()

        add_publisher(cursor, "Hearst")
        add_publisher(cursor, "Conde Nast")
        add_publisher(cursor, "Time USA")
        add_magazine(cursor, "Cosmopolitan", "Hearst")
        add_magazine(cursor, "Vogue", "Conde Nast")
        add_magazine(cursor, "Time", "Time USA")
        add_subscriber(cursor, "Alice Smith", "123 Main Street")
        add_subscriber(cursor, "Bob Jones", "456 Oak Street")
        add_subscriber(cursor, "Carol Brown", "789 Pine Street")
        add_subscription(cursor, "Alice Smith", "123 Main Street", "Cosmopolitan", "2027-12-31")
        add_subscription(cursor, "Bob Jones", "456 Oak Street", "Vogue", "2027-12-31")
        add_subscription(cursor, "Carol Brown", "789 Pine Street", "Time", "2027-12-31")

        conn.commit()

                # Retrieve all subscribers
        print("\nAll subscribers:")
        cursor.execute("SELECT * FROM subscribers")
        results = cursor.fetchall()

        for row in results:
            print(row)

        # Retrieve all magazines sorted by name
        print("\nMagazines sorted by name:")
        cursor.execute("SELECT * FROM magazines ORDER BY name")
        results = cursor.fetchall()

        for row in results:
            print(row)

        # Retrieve magazines for a particular publisher
        print("\nMagazines published by Hearst:")
        cursor.execute("""
            SELECT magazines.name
            FROM magazines
            JOIN publishers
            ON magazines.publisher_id = publishers.publisher_id
            WHERE publishers.name = ?
        """, ("Hearst",))

        results = cursor.fetchall()

        for row in results:
            print(row)

    conn.close()

except sqlite3.Error as e:
    print(e)