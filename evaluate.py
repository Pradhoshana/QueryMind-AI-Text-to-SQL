"""Accuracy test: compares the model's results with hand-written correct SQL."""
from llm import to_sql
from safe_sql import run_query

J = "FROM orders o JOIN products p ON p.id=o.product_id JOIN customers c ON c.id=o.customer_id"
CASES = [
    ("How many customers are there?", "SELECT COUNT(*) FROM customers"),
    ("How many orders were placed?", "SELECT COUNT(*) FROM orders"),
    ("What is the total revenue?", f"SELECT SUM(p.price*o.quantity) {J}"),
    ("Total revenue by city", f"SELECT c.city, SUM(p.price*o.quantity) {J} GROUP BY c.city"),
    ("Total quantity sold per category", f"SELECT p.category, SUM(o.quantity) {J} GROUP BY p.category"),
    ("Number of customers in each city", "SELECT city, COUNT(*) FROM customers GROUP BY city"),
    ("Which product has the highest price?", "SELECT name FROM products ORDER BY price DESC LIMIT 1"),
    ("How many orders were placed in March 2026?",
     "SELECT COUNT(*) FROM orders WHERE order_date LIKE '2026-03%'"),
]

def same(a, b):
    norm = lambda rows: sorted(str(tuple(round(v, 2) if isinstance(v, float) else v for v in r))
                               for r in rows)
    return norm(a) == norm(b)

if __name__ == "__main__":
    passed = 0
    for question, gold in CASES:
        try:
            ok = same(run_query(to_sql(question))[1], run_query(gold)[1])
        except Exception as e:
            ok = False
            print("  error:", e)
        passed += ok
        print("PASS" if ok else "FAIL", question)
    print(f"Accuracy: {passed}/{len(CASES)}")
