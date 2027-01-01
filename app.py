import sqlite3

import pandas as pd
import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"


def connect():
    # Read-only connection, so no query can change the data
    return sqlite3.connect("file:shop.db?mode=ro", uri=True)


def get_schema():
    con = connect()
    rows = con.execute("SELECT sql FROM sqlite_master WHERE type='table'").fetchall()
    con.close()
    return "\n".join(row[0] for row in rows)


def make_sql(question):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    prompt = f"""You write SQLite queries.
Schema:
{get_schema()}
Return only one SELECT query, with no explanation or markdown.
Question: {question}"""
    reply = client.models.generate_content(model=MODEL, contents=prompt)
    return reply.text.replace("```sql", "").replace("```", "").strip()


st.title("Text-to-SQL Assistant")
st.caption("Tables: customers, orders")
question = st.text_input("Ask a question in English")

if st.button("Run") and question:
    try:
        sql = make_sql(question)
        st.code(sql, language="sql")
        if not sql.lower().startswith("select"):
            st.error("Only SELECT queries are allowed.")
        else:
            con = connect()
            st.dataframe(pd.read_sql_query(sql, con))
            con.close()
    except Exception as e:
        st.error(f"Something went wrong: {e}")
