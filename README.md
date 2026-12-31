# QueryMind AI – Natural Language to SQL Analyst

**QueryMind AI** is an AI-powered desktop application that converts natural language questions into SQL queries, executes them against a SQLite database, and presents the results through interactive tables and data visualizations.

The application uses Google's Gemini AI to understand user questions and generate SQL queries, making database analysis easier without requiring users to write SQL manually.

## Key Features

- **AI-Powered SQL Generation:** Convert natural language questions into SQL queries using Gemini AI.
- **SQL Query Execution:** Execute generated queries against a SQLite database.
- **Interactive Result Tables:** Display query results in an organized table format.
- **Data Analytics:** Visualize query results using charts.
- **SQL Code Display:** View and copy generated SQL queries.
- **CSV Export:** Export query results for further analysis.
- **Desktop Application:** Access the application through a Windows desktop interface using PyWebView.
- **Database Integration:** Work with structured sales data stored in SQLite.
- **Error Handling:** Handle API and SQL execution errors.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Flask | Backend web framework |
| Google Gemini API | Natural language understanding and SQL generation |
| SQLite | Database management |
| HTML | Application interface |
| CSS | User interface styling |
| JavaScript | Frontend interactions |
| PyWebView | Windows desktop interface |
| Matplotlib | Data visualization |
| PyInstaller | Desktop executable packaging |
| Inno Setup | Windows installer creation |

## Application Workflow

1. User enters a question in natural language.
2. Gemini AI processes the question.
3. The application generates an SQL query based on the database schema.
4. The generated SQL query is validated and executed.
5. Query results are retrieved from SQLite.
6. Results are displayed in tables and charts.
7. Users can copy SQL or export results to CSV.

## Sample Questions

Users can ask questions such as:

- Show total revenue for each city.
- Which product has generated the highest total revenue?
- Show total revenue by product.
- Display sales information for each customer.

### Example Query Result

| Product Name | Total Revenue |
|---|---:|
| Laptop | 11,385,000.00 |

*Example result from the project's sample sales database.*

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

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Pradhoshana/QueryMind-AI-Text-to-SQL.git
```

### 2. Navigate to the Project Directory

```bash
cd QueryMind-AI-Text-to-SQL
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create your Gemini API key through Google AI Studio.

Set the API key as a Windows user environment variable:

```cmd
setx GEMINI_API_KEY "YOUR_GEMINI_API_KEY"
```

Optionally configure the Gemini model:

```cmd
setx GEMINI_MODEL "YOUR_SUPPORTED_GEMINI_MODEL"
```

Close and reopen CMD after setting the environment variables.

**Security:** Never commit API keys, passwords, or other credentials to GitHub.

### 5. Launch the Desktop Application

```bash
python desktop.py
```

The QueryMind AI desktop application will launch on Windows.

## Build Windows Executable

To package the application using PyInstaller:

```bash
python -m PyInstaller --noconfirm --clean "QueryMindAI.spec"
```

The packaged application will be available inside:

```text
dist/QueryMindAI/
```

## Build Windows Installer

Install Inno Setup and compile the installer script:

```cmd
"%LOCALAPPDATA%\Programs\Inno Setup 7\ISCC.exe" "Installer_Output\QueryMindAI_Setup.iss"
```

The generated installer can be distributed to Windows users. Users must configure their own Gemini API key to use AI functionality.

## Testing

Run the project tests using:

```bash
python -m pytest
```

Check Python syntax using:

```bash
python -m py_compile desktop.py app.py llm.py safe_sql.py
```

## Sample Data

The included sample sales data is fictional and intended for demonstration and testing purposes.

## Security and Limitations

- Gemini API access requires a valid API key.
- AI-generated SQL should always be validated before execution.
- Application functionality depends on API availability and network connectivity.
- The application is designed for demonstration and analytical purposes using sample sales data.

## Future Enhancements

- Support for additional database systems.
- Advanced analytics and reporting.
- Improved query explanation capabilities.
- Expanded database and user configuration options.

## Author

**Pradhoshana**

GitHub Repository:
https://github.com/Pradhoshana/QueryMind-AI-Text-to-SQL

## License

No open-source license has currently been specified.
