# Text-to-SQL Assistant

Ask a question in English, get the SQL query and its result.
Built with Python, Streamlit, SQLite and Gemini.

## Run (Windows, inside this folder)
    python -m venv venv
    venv\Scripts\activate.bat      (PowerShell: venv\Scripts\Activate.ps1)
    pip install -r requirements.txt
    streamlit run app.py

Before running, put your Google AI Studio key in `.streamlit/secrets.toml`.
`shop.db` is included. Run `python db.py` only to reset it.

## Files
- app.py: the screen, the prompt to Gemini, and query execution
- db.py: creates the sample database
- shop.db: sample customers and orders
- requirements.txt: libraries needed

## How it works
1. The app reads the table definitions from the database.
2. It sends them with your question to Gemini.
3. Gemini returns a SQL query.
4. The app accepts it only if it starts with SELECT.
5. SQLite runs it on a read-only connection and the result is shown.

## Questions to prepare
**Why send the schema?** So the model knows the real table and column names.

**How is the data protected?** A SELECT check, plus a read-only connection.

**What if the SQL is wrong?** An invalid query shows an error. A valid but
incorrect query gives a wrong answer, so check the SQL shown on screen.

**Is this RAG?** No. The whole schema goes into the prompt; nothing is searched.

**How would you improve it?** Retry on errors, support CSV upload, keep history.

## Deploy
Upload app.py, db.py, shop.db, requirements.txt and README.md to GitHub.
Do NOT upload `.streamlit/secrets.toml`. On share.streamlit.io, create the app
from app.py and paste the key line under Advanced settings, Secrets.
