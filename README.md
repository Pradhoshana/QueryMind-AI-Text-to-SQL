# QueryMind AI – Text-to-SQL Analyst

**Ask business questions in plain English and get SQL queries, results, and visual charts using AI.**

QueryMind AI is an AI-powered Text-to-SQL desktop application built with Python, Flask, SQLite, Gemini AI, and PyWebView.

## Features

- Convert natural-language questions into SQL queries.
- AI-powered SQL generation using Google Gemini.
- Display SQL query results in tables.
- Visualize data using charts.
- Export query results to CSV.
- Query history.
- SQL safety controls.
- Windows desktop application with a graphical interface.

## Download and Installation

**Latest Release: v1.0.0**

Download the Windows installer:

[Download QueryMind AI Setup](https://github.com/Pradhoshana/QueryMind-AI-Text-to-SQL/releases/latest)

1. Download `QueryMindAI_Setup.exe`.
2. Run the installer.
3. Follow the installation instructions.
4. Launch QueryMind AI from the desktop shortcut.

## Requirements

- Windows 10 or Windows 11
- Google Gemini API key for AI-powered query generation

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Never share or commit your API key.

## Run from Source

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the sample database:

```bash
python make_db.py
```

Set your Gemini API key in Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your-key"
```

Launch the desktop application:

```bash
python desktop.py
```

To run the Flask web application separately:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Testing

Run application and safety tests:

```bash
python -m pytest
```

Evaluate SQL generation accuracy (requires an API key):

```bash
python evaluate.py
```

## Security and Safety

- Read-only database access.
- SQLite authorizer restricts database operations.
- Single-statement SQL execution.
- Query execution time limit.
- Result row limit.
- API keys must be stored securely and must never be committed to GitHub.

## Technology Stack

- Python
- Flask
- Google Gemini AI
- SQLite
- PyWebView
- HTML, CSS, and JavaScript
- PyInstaller
- Inno Setup

## Project Structure

```text
text2sql/
├── app.py
├── desktop.py
├── llm.py
├── safe_sql.py
├── make_db.py
├── evaluate.py
├── test_app.py
├── requirements.txt
├── QueryMindAI.spec
├── README.md
└── templates/
    └── index.html
```

## Sample Data

The included sample sales data is fictional and intended for demonstration and testing purposes.

## License

No open-source license has currently been specified.
