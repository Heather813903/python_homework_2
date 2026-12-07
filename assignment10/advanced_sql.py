import sqlite3

try:
    conn = sqlite3.connect("../db/lesson.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    # Task 1: Complex JOINs with Aggregation
    query = """
    SELECT orders.order_id, SUM(products.price * line_items.quantity) AS total_price
    FROM orders
    JOIN line_items ON orders.order_id = line_items.order_id
    JOIN products ON line_items.product_id = products.product_id
    GROUP BY orders.order_id
    ORDER BY orders.order_id
    LIMIT 5;
    """

    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(row)

            # Task 2: Understanding Subqueries
    query = """
    SELECT customers.customer_name, AVG(total_price) AS average_total_price
    FROM customers
    LEFT JOIN (
        SELECT orders.customer_id AS customer_id_b,
               SUM(products.price * line_items.quantity) AS total_price
        FROM orders
        JOIN line_items ON orders.order_id = line_items.order_id
        JOIN products ON line_items.product_id = products.product_id
        GROUP BY orders.order_id
    )
    ON customers.customer_id = customer_id_b
    GROUP BY customers.customer_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

except sqlite3.Error as e:
    print(e)