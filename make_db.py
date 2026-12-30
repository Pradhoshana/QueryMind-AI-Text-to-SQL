"""Creates sales.db with made-up sample data."""
import random, sqlite3
from datetime import date, timedelta

def build(path="sales.db"):
    rng = random.Random(42)
    con = sqlite3.connect(path)
    con.executescript("""
    DROP TABLE IF EXISTS orders; DROP TABLE IF EXISTS products; DROP TABLE IF EXISTS customers;
    CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, city TEXT);
    CREATE TABLE products(id INTEGER PRIMARY KEY, name TEXT, category TEXT, price REAL);
    CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id),
        product_id INTEGER REFERENCES products(id), quantity INTEGER, order_date TEXT);
    """)
    cities = ["Chennai", "Coimbatore", "Bangalore", "Madurai"]
    con.executemany("INSERT INTO customers VALUES(?,?,?)",
        [(i, f"Customer {i}", rng.choice(cities)) for i in range(1, 51)])
    products = [("Laptop", "Electronics", 55000), ("Phone", "Electronics", 20000),
        ("Headphones", "Electronics", 2000), ("Desk", "Furniture", 7000),
        ("Chair", "Furniture", 4500), ("Notebook", "Stationery", 60), ("Pen", "Stationery", 20)]
    con.executemany("INSERT INTO products VALUES(?,?,?,?)",
        [(i, *p) for i, p in enumerate(products, 1)])
    con.executemany("INSERT INTO orders VALUES(?,?,?,?,?)",
        [(i, rng.randint(1, 50), rng.randint(1, 7), rng.randint(1, 5),
          str(date(2026, 1, 1) + timedelta(rng.randrange(360)))) for i in range(1, 501)])
    con.commit()
    con.close()

if __name__ == "__main__":
    build()
    print("Created sales.db")
