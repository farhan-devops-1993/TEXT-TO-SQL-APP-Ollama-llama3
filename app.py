from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")  # default Ollama URL

# Function to call the Ollama LLaMA 3 model
def get_llama3_response(question, prompt):
    full_prompt = prompt[0] + "\n\n" + question
    payload = {
        "model": "llama3",
        "prompt": full_prompt,
        "stream": False
    }
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    result = response.json()
    return result['response'].strip()

# Function to retrieve query from the database
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    try:
        cur.execute(sql)
        rows = cur.fetchall()
    except Exception as e:
        rows = [("Error executing SQL:", str(e))]
    conn.commit()
    conn.close()
    return rows

# Define your prompt
prompt = [
    """
    You are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns - NAME, CLASS, 
    SECTION, MARKS.

    Example 1: How many entries of records are present?
    SQL: SELECT COUNT(*) FROM STUDENT;

    Example 2: Tell me all the students studying in Data Science class?
    SQL: SELECT * FROM STUDENT WHERE CLASS="Data Science";

    Only return the SQL query with no explanation or markdown formatting.
    """
]

# Streamlit App UI
st.set_page_config(page_title="LLaMA 3 SQL Assistant")
st.header("Ollama (LLaMA 3) App to Retrieve SQL Data")

question = st.text_input("Enter your question:", key="input")
submit = st.button("Ask the question")

if submit and question:
    with st.spinner("Generating SQL using LLaMA 3..."):
        sql_query = get_llama3_response(question, prompt)
        st.code(sql_query, language="sql")
        results = read_sql_query(sql_query, "student.db")

    st.subheader("Query Results")
    for row in results:
        st.write(row)
