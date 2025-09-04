import asyncio
from agents import Agent, Runner
from openai import OpenAI
import pandas as pd
from sqlalchemy import create_engine, text
import re

client = OpenAI()
DATABASE_URL = "sqlite:///../network_performance.db"
engine = create_engine(DATABASE_URL, echo=False)

SCHEMA = "Table: network_performance; Columns: id, timestamp, latency, bandwidth, packet_loss. Baseline: latency 0-22 ms, bandwidth 99-105 Mbps, packet_loss 0-0.2%."
BASELINE = {
    "latency": {"min": 0, "max": 20},
    "bandwidth": {"min": 99, "max": 105},
    "packet_loss": {"min": 0, "max": 0.2},
}


class TextToSQLAgent(Agent):
    def __init__(self):
        super().__init__(name="TextToSQLAgent")

    async def run(self, prompt: str) -> dict:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert SQL assistant for a table called network_performance with columns id, timestamp, latency, bandwidth, packet_loss. When asked a question, respond with only the SQL query, without any explanation or code block formatting.",
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=150,
        )
        sql = response.choices[0].message.content.strip()
        # Remove code block markers if present
        sql = re.sub(r"```sql\n(.*?)\n```", r"\1", sql, flags=re.DOTALL)
        return {"sql_query": sql}


class SQLQueryAgent(Agent):
    def __init__(self):
        super().__init__(name="SQLQueryAgent")

    async def run(self, input_data: dict) -> pd.DataFrame:
        sql_query = input_data["sql_query"]
        with engine.connect() as conn:
            result = conn.execute(text(sql_query))
            df = pd.DataFrame(result.fetchall(), columns=result.keys())
            return df


class BaselineAnalysisAgent(Agent):
    def __init__(self):
        super().__init__(name="BaselineAnalysisAgent")

    async def run(
        self,
        df: pd.DataFrame,
        prompt: str,
        schema: str = SCHEMA,
        baseline: dict = BASELINE,
    ) -> str:
        data_summary = df.to_dict(orient="records")
        system_message = (
            f"You are a network analysis expert. Given the following schema: {schema} "
            f"and baseline thresholds: {baseline}. "
            "Compare the provided data with the baseline and answer the user's prompt. "
            "If any metric is outside the baseline, specify which rows and metrics are abnormal. "
            "Otherwise, state that all data is normal."
        )
        user_message = f"Prompt: {prompt}\nData: {data_summary}"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message},
            ],
            max_tokens=300,
        )
        return response.choices[0].message.content.strip()


async def main():
    user_input = input("Enter your question to Check resource utilization and identify or optimise resource usage: ")
    text_to_sql_agent = TextToSQLAgent()
    sql_query_dict = await text_to_sql_agent.run(user_input)
    print(f"Generated SQL: {sql_query_dict['sql_query']}")

    sql_query_agent = SQLQueryAgent()
    df = await sql_query_agent.run(sql_query_dict)
    print("Query Results:")
    print(df)

    baseline_analysis_agent = BaselineAnalysisAgent()
    analysis_prompt = "Are there any abnormal values in the data? List details."
    result = await baseline_analysis_agent.run(df, analysis_prompt)
    print("Analysis:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
