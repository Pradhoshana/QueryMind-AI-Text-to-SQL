import pytest
import app as web
import evaluate, make_db
from safe_sql import run_query

@pytest.fixture(autouse=True)
def db(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    make_db.build()

def test_select_works():
    assert run_query("SELECT COUNT(*) FROM orders")[1] == [(500,)]

@pytest.mark.parametrize("sql", [
    "DELETE FROM orders", "DROP TABLE orders", "UPDATE products SET price=0",
    "SELECT 1; DROP TABLE orders", "PRAGMA table_info(orders)",
    "ATTACH DATABASE 'x.db' AS x"])
def test_dangerous_sql_blocked(sql):
    with pytest.raises(Exception):
        run_query(sql)

def test_slow_query_stopped():
    with pytest.raises(Exception):
        run_query("WITH RECURSIVE t(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM t) "
                  "SELECT SUM(n) FROM t", timeout=0.2)

def test_gold_queries_run():
    for _, gold in evaluate.CASES:
        assert run_query(gold)[1]

def test_page_shows_chart(monkeypatch):
    monkeypatch.setattr(web, "to_sql", lambda q: "SELECT city, COUNT(*) FROM customers GROUP BY city")
    page = web.app.test_client().post("/", data={"question": "x"}).text
    assert "data:image/png" in page and "Chennai" in page
