
"""Turns an English question into SQL using the Gemini API."""
import os
import re
import sqlite3
import time

import requests

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

RETRY_STATUS_CODES = {429, 500, 502, 503, 504}
MAX_ATTEMPTS = 3
REQUEST_TIMEOUT = (10, 60)


def schema(db="sales.db"):
    con = sqlite3.connect(db)
    try:
        rows = con.execute(
            "SELECT sql FROM sqlite_master WHERE type='table'"
        ).fetchall()
        return "\n".join(r[0] for r in rows if r[0])
    finally:
        con.close()


def clean(text):
    return re.sub(
        r"^```(?:sql)?|```$",
        "",
        text.strip(),
        flags=re.I
    ).strip()


def to_sql(question, db="sales.db"):
    key = os.environ.get("GEMINI_API_KEY")

    if not key:
        raise RuntimeError(
            "Set the GEMINI_API_KEY environment variable first."
        )

    prompt = (
        f"You write SQLite queries. Schema:\n{schema(db)}\n"
        "Cities: Chennai, Coimbatore, Bangalore, Madurai. "
        "Revenue = price * quantity.\n"
        "Reply with one SELECT query only, no explanation. "
        "For charts, put the label first and the number second.\n"
        f"Question: {question}"
    )

    url = (
        f"https://generativelanguage.googleapis.com/"
        f"v1beta/models/{MODEL}:generateContent"
    )

    last_error = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            response = requests.post(
                url,
                headers={"x-goog-api-key": key},
                json={
                    "contents": [
                        {"parts": [{"text": prompt}]}
                    ]
                },
                timeout=REQUEST_TIMEOUT
            )

            if response.status_code in RETRY_STATUS_CODES:
                last_error = (
                    f"Gemini temporarily unavailable "
                    f"(HTTP {response.status_code})."
                )

                if attempt < MAX_ATTEMPTS:
                    time.sleep(2 ** attempt)
                    continue

                raise RuntimeError(
                    f"{last_error} Please try again later."
                )

            if not response.ok:
                raise RuntimeError(
                    f"Gemini error {response.status_code}: "
                    f"{response.text[:300]}"
                )

            data = response.json()
            candidates = data.get("candidates", [])

            if not candidates:
                raise RuntimeError(
                    "Gemini returned no SQL response. "
                    "Please try again."
                )

            content = candidates[0].get("content", {})
            parts = content.get("parts", [])

            sql_text = "".join(
                part.get("text", "") for part in parts
            )

            sql = clean(sql_text)

            if not sql:
                raise RuntimeError(
                    "Gemini returned an empty SQL response."
                )

            return sql

        except (requests.Timeout, requests.ConnectionError) as error:
            last_error = (
                f"Gemini connection problem: {error}"
            )

            if attempt < MAX_ATTEMPTS:
                time.sleep(2 ** attempt)
                continue

            raise RuntimeError(
                "Gemini did not respond after 3 attempts. "
                "Please check your internet connection and try again."
            ) from error

    raise RuntimeError(
        last_error or "Gemini request failed. Please try again."
    )
