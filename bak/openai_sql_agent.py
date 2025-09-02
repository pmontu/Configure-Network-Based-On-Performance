from openai import OpenAI
import pandas as pd

client = OpenAI()
from sqlalchemy import create_engine, text

DATABASE_URL = "sqlite:///../network_performance.db"
engine = create_engine(DATABASE_URL, echo=False)

def text_to_sql_query(prompt: str) -> str:
    """
    Use OpenAI to generate an SQL query from a natural language prompt.
    """
    response = client.chat.completions.create(model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are an expert SQL assistant for a table called network_performance with columns id, timestamp, latency, bandwidth, packet_loss. When asked a question, respond with only the SQL query, without any explanation or code block formatting."},
        {"role": "user", "content": prompt}
    ],
    max_tokens=150)
    sql_query = response.choices[0].message.content.strip()
    return sql_query

def run_sql_query(sql_query: str):
    """
    Execute the SQL query using SQLAlchemy and return results as a pandas DataFrame.
    """
    with engine.connect() as conn:
        result = conn.execute(text(sql_query))
        df = pd.DataFrame(result.fetchall(), columns=result.keys())
        return df

if __name__ == "__main__":
    prompt = input("Enter your question about network performance: ")
    sql_query = text_to_sql_query(prompt)
    print(f"Generated SQL: {sql_query}")
    df = run_sql_query(sql_query)
    print("Results:")
    print(df)
