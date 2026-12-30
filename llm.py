"""Turns an English question into SQL using the Gemini API."""
import os, re, sqlite3
import requests

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

def schema(db="sales.db"):
    con = sqlite3.connect(db)
    rows = con.execute("SELECT sql FROM sqlite_master WHERE type='table'").fetchall()
    con.close()
    return "\n".join(r[0] for r in rows)

def clean(text):
    return re.sub(r"^```(?:sql)?|```$", "", text.strip(), flags=re.I).strip()

def to_sql(question, db="sales.db"):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("Set the GEMINI_API_KEY environment variable first.")
    prompt = (f"You write SQLite queries. Schema:\n{schema(db)}\n"
              "Cities: Chennai, Coimbatore, Bangalore, Madurai. Revenue = price * quantity.\n"
              "Reply with one SELECT query only, no explanation. "
              f"For charts, put the label first and the number second.\nQuestion: {question}")
    r = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        headers={"x-goog-api-key": key},
        json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=60)
    if not r.ok:
        raise RuntimeError(f"Gemini error {r.status_code}: {r.text[:300]}")
    parts = r.json()["candidates"][0]["content"]["parts"]
    return clean("".join(p.get("text", "") for p in parts))
