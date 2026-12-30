# Text-to-SQL Analyst

Ask a business question in plain English; get the SQL, a table and a chart.

## Run
    pip install -r requirements.txt
    python make_db.py
    export GEMINI_API_KEY=your-key      # Windows PowerShell: $env:GEMINI_API_KEY="your-key"
    python app.py                       # open http://127.0.0.1:5000

Get a key from https://aistudio.google.com. Never commit it.

## Test
    python -m pytest      # safety and app tests, no key needed
    python evaluate.py    # accuracy on 8 questions, needs a key

## Safety
Read-only connection, SQLite authorizer (reads only), one statement, time limit, row limit.
The sample data is made up.
